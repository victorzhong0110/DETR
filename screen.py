from experiment_log import active,emit
from pathlib import Path
import torch,numpy as np,sys,json,time,io,base64,zlib,hashlib
from PIL import Image
from torchvision.ops import box_iou,box_convert,batched_nms
from pycocotools.coco import COCO
from pycocotools.cocoeval import COCOeval
from scipy.optimize import linear_sum_assignment
from datasets.transforms import resize
from datasets.coco import make_coco_transforms
from util.misc import nested_tensor_from_tensor_list
from models import build_model,backbone
from main import get_args_parser
torch.manual_seed(42);torch.set_num_threads(3)
out=active()/'outputs';cfg=json.load(open(active()/'plan.json'));P={k:Path(v) for k,v in cfg['inputs'].items()};mode=cfg['parameters'].get('arm',sys.argv[1])
def model():
 args=get_args_parser().parse_args(['--device','cpu']);backbone.is_main_process=lambda:False
 net,_,_=build_model(args)
 with torch.serialization.safe_globals([__import__('argparse').Namespace]):
  net.load_state_dict(torch.load(P['weights'],map_location='cpu',weights_only=True)['model'])
 return net.requires_grad_(False).eval()
def prep(im,a=800,b=1333):
 x,_=resize(im,None,a,b);return make_coco_transforms('val').transforms[-1](x,None)[0]
def pack(path,**data):
 b=io.BytesIO();np.savez(b,**{k:v.detach().numpy() if torch.is_tensor(v) else v for k,v in data.items()})
 raw=base64.b64encode(zlib.compress(b.getvalue(),3))
 for i in range(0,len(raw),540000):(out/f'{path}.{i//540000:03}.b64').open('xb').write(raw[i:i+540000])
def unpack(path):
 return np.load(io.BytesIO(zlib.decompress(base64.b64decode(b''.join(f.read_bytes() for f in sorted(path.parent.glob(path.name+'.*.b64')))))))
def save(z):
 (out/'summary.json').open('x').write(json.dumps(z,allow_nan=False)+'\n');print(z)
def decode(logits,boxes,wh):
 s,c=logits.softmax(-1)[:,:-1].max(-1)
 return torch.column_stack((s,c,box_convert(boxes,'cxcywh','xyxy')*wh))
def evaluate(rows,zs,gt,coarse=False):
 pred=[];hits=0;count=0;dup=0
 for j,(r,z) in enumerate(zip(rows,zs,strict=True)):
  assert torch.isfinite(z).all()
  idx=r['id'];an=[a for a in gt.imgToAnns[idx] if not a['iscrowd'] and a['area']>0]
  g=box_convert(torch.tensor([a['bbox'] for a in an]).float().reshape(-1,4),'xywh','xyxy')
  y=torch.tensor([a['category_id'] for a in an])
  iou=box_iou(z[:,2:],g);ok=(iou>=.5)&(z[:,1,None]==y)
  l,k=linear_sum_assignment(((101+iou)*ok).numpy(),maximize=True)
  hit=int(ok[l,k].sum());hits+=hit;count+=len(y);dup+=int(ok.any(1).sum())-hit
  emit('eval',step=j,image=idx,hit=hit,n=len(y),slots=l,targets=k)
  for p,c,b in zip(z[:,0],z[:,1],box_convert(z[:,2:],'xyxy','xywh')):pred.append(dict(image_id=idx,category_id=int(c),bbox=b.tolist(),score=float(p)))
 e=COCOeval(gt,gt.loadRes(pred),'bbox');e.params.imgIds=[r['id'] for r in rows];e.evaluate();e.accumulate();e.summarize()
 return dict(AP=e.stats[0]*100,AP75=e.stats[2]*100,APS=e.stats[3]*100,APL=e.stats[5]*100,AR=e.stats[8]*100,hits=hits,n=count,dup=dup)
if __name__=='__main__':
 net=model();tr=net.transformer;rows=json.load(open(P['ids']))[:64];gt=COCO(str(P['ann']))
 dest=Path('../data/prefix');dest.mkdir(exist_ok=True)
 zs=[];lows=[];crops=[];density=[]
 with torch.no_grad():
  for j,r in enumerate(rows):
   im=Image.open(P['pics']/r['file_name']).convert('RGB');w,h=im.size;wh=torch.tensor([w,h]*2)
   start=time.monotonic()
   feats,pos=net.backbone(nested_tensor_from_tensor_list([prep(im)]))
   src=net.input_proj(feats[-1].tensors);p=pos[-1].flatten(2).permute(2,0,1);mask=feats[-1].mask.flatten(1)
   m=src.flatten(2).permute(2,0,1);mem=tr.encoder(m,src_key_padding_mask=mask,pos=p)
   q=net.query_embed.weight[:,None];u=torch.zeros_like(q)
   for i,l in enumerate(tr.decoder.layers):
    u=l(u,mem,memory_key_padding_mask=mask,pos=p,query_pos=q)
    if i==2:
     f=dest/f'{j}.npz';np.savez(f,m=m,p=p,mem=mem,u=u,shape=src.shape[-2:])
     a=tr.decoder.norm(u)[:,0];z=decode(net.class_embed(a),net.bbox_embed(a).sigmoid(),wh)
   a=tr.decoder.norm(u)[:,0];zs.append(decode(net.class_embed(a),net.bbox_embed(a).sigmoid(),wh))
   density.append(z)
   emit('source',step=j,image=r['id'],digest=hashlib.sha256(f.read_bytes()).hexdigest(),time=time.monotonic()-start)
 pack('orig',z=torch.stack(zs),third=torch.stack(density));save(evaluate(rows,zs,gt))
