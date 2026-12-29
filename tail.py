import sys,json,time
from pathlib import Path
import numpy as np,torch
from PIL import Image
from torchvision.ops import batched_nms,box_convert,box_iou
from scipy.optimize import linear_sum_assignment
from experiment_log import active,emit
from main import get_args_parser
from models import build_model,backbone
from datasets.coco import make_coco_transforms
from util.misc import nested_tensor_from_tensor_list
from pycocotools.coco import COCO
from pycocotools.cocoeval import COCOeval
from collections import Counter
mode=sys.argv[1];d=active();out=d/'outputs';cfg=json.load(open(d/'plan.json'));P={k:Path(v) for k,v in cfg['inputs'].items()}
torch.manual_seed(42);torch.set_num_threads(4)
args=get_args_parser().parse_args(['--device','cpu']);backbone.is_main_process=lambda:False
net,_,_=build_model(args)
with torch.serialization.safe_globals([__import__('argparse').Namespace]):
 net.load_state_dict(torch.load(P['weights'],map_location='cpu',weights_only=True)['model'],strict=True)
net.eval();prep=make_coco_transforms('val')
tr=net.transformer;dec=tr.decoder
if mode in ["zero","damage"]:
 for j,l in enumerate(dec.layers[3:]):
  if mode=="zero":l.self_attn.register_forward_hook(lambda m,a,r:(torch.zeros_like(r[0]),r[1]))
  else:
   with torch.no_grad():
    w=l.self_attn.in_proj_weight;g=torch.Generator().manual_seed(42+j);idx=torch.randperm(w.numel(),generator=g)[:round(.30*w.numel())];w.view(-1)[idx]=0
    emit("damage",step=j+4,seed=42+j,removed=len(idx),total=w.numel())
def head(h):
 return torch.cat([net.class_embed(h),net.bbox_embed(h).sigmoid()],-1)
def parse(a):
 scores,cl=a[:,:92].softmax(-1)[:,:91].max(-1)
 return scores,cl,box_convert(a[:,92:],'cxcywh','xyxy')
def measure(a,g,y):
 s,c,b=parse(a);iou=box_iou(b,g);ok=(iou>=.5)&(c[:,None]==y)
 ii,jj=linear_sum_assignment(((101+iou)*ok).numpy(),maximize=True)
 h={int(j) for i,j in zip(ii,jj) if ok[i,j]}
 used=set();dup=0
 for k in s.argsort(descending=True,stable=True):
  cand=torch.where(ok[k])[0].tolist()
  av=[j for j in cand if j not in used]
  if av:used.add(max(av,key=lambda j:iou[k,j]))
  elif cand:dup+=1
 return h,dup
gt=COCO(str(P['ann']));pred=[];ids=[];tot=Counter();buf=[]
with torch.inference_mode():
 for j,r in enumerate(json.load(open(P['ids']))[:cfg['parameters']['n']]):
  idx=r['id'];ids.append(idx);wh=torch.tensor([r['width'],r['height']]*2)
  ref=torch.from_numpy(np.load(P['part1' if j<8 else 'part2']/f'{j:03}.npy'))
  im,_=prep(Image.open(P['images']/r['file_name']).convert('RGB'),None)
  t=time.monotonic()
  feats,pos=net.backbone(nested_tensor_from_tensor_list([im]))
  src,mask=feats[-1].decompose();pos=pos[-1].flatten(2).permute(2,0,1);mask=mask.flatten(1)
  mem=tr.encoder(net.input_proj(src).flatten(2).permute(2,0,1),src_key_padding_mask=mask,pos=pos)
  q=net.query_embed.weight[:,None,:];h=torch.zeros_like(q)
  for l in dec.layers[:3]:h=l(h,mem,memory_key_padding_mask=mask,pos=pos,query_pos=q)
  a=head(dec.norm(h)[:,0]);prefix=(a-ref[2]).abs().max().item()
  assert prefix<=1e-5 and torch.equal(parse(a)[1],parse(ref[2])[1])
  s,c,b=parse(a);order=s.argsort(descending=True,stable=True)
  k=torch.arange(100)
  if mode=='top':k=order[:50]
  if mode=='distinct':
   kept=batched_nms(b+1,s,c,.7)
   k=torch.cat((kept,order[~torch.isin(order,kept)]))[:50]
  t1=time.monotonic();h=h[k];q=q[k];arr=[]
  for l in dec.layers[3:]:
   h=l(h,mem,tgt_mask=~torch.eye(len(k),dtype=torch.bool) if mode=='self' else None,memory_key_padding_mask=mask,pos=pos,query_pos=q)
   arr.append(head(dec.norm(h)[:,0]))
  z=torch.stack(arr);assert torch.isfinite(z).all()
  t2=time.monotonic();delta=float((z-ref[3:]).abs().max()) if mode=='identity' else None
  if mode=='identity':assert delta<=1e-5 and torch.equal(parse(z[-1])[1],parse(ref[-1])[1])
  buf.append(z.numpy())
  if len(buf)==4:
   np.save(out/f'block-{j-3:03}.npy',np.stack(buf));buf=[]
  anns=[v for v in gt.imgToAnns[idx] if not v.get('iscrowd') and v['area']>0]
  g=box_convert(torch.tensor([v['bbox'] for v in anns]).reshape(-1,4)/wh,'xywh','xyxy').clamp(0,1)
  y=torch.tensor([v['category_id'] for v in anns]);h0,d0=measure(ref[-1],g,y);h1,d1=measure(z[-1],g,y)
  near=set()
  for m in range(len(g)):
   dist=torch.cdist((g[:,:2]+g[:,2:])*wh[:2]/2,(g[:,:2]+g[:,2:])*wh[:2]/2)[m]
   size=((g[:,2:]-g[:,:2])*wh[:2]).norm(dim=1);dist/=torch.maximum(size,size[m]);dist[y!=y[m]]=99;dist[m]=99
   if dist.min()<=1:near.add(tuple(sorted([m,int(dist.argmin())])))
  both=[v for v in near if set(v)<=h0]
  row=dict(gt=len(y),before=len(h0),after=len(h1),dup0=d0,dup1=d1,neighbor=len(both),hurt=sum(not set(v)<=h1 for v in both),lost=len(h0-h1),new=len(h1-h0))
  tot.update(row)
  emit('tail',step=j,image=idx,slots=k,prefix_error=prefix,max_abs=delta,counts=row,old=sorted(h0),new=sorted(h1),prefix_s=t1-t,tail_s=t2-t1)
  s,c,b=parse(z[-1])
  for v,label,score in zip(box_convert(b*wh,'xyxy','xywh'),c,s):pred.append(dict(image_id=idx,bbox=v.tolist(),category_id=int(label),score=float(score)))
e=COCOeval(gt,gt.loadRes(pred),'bbox');e.params.imgIds=ids;e.evaluate();e.accumulate();e.summarize()
tot.update(dict(AP=e.stats[0],APS=e.stats[3],AR=e.stats[8]))
(out/'summary.json').write_text(json.dumps(dict(tot)));print(tot)
