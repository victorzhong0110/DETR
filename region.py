from pathlib import Path
from experiment_log import emit,active
from pycocotools.coco import COCO
from pycocotools.cocoeval import COCOeval
import sys,json,torch,numpy as np,time
from scipy.special import softmax
from PIL import Image
from main import get_args_parser
from models import build_model,backbone
from datasets.coco import make_coco_transforms
from datasets.transforms import resize
from torchvision.ops import box_convert,batched_nms,box_iou
from scipy.optimize import linear_sum_assignment
torch.set_num_threads(2);torch.manual_seed(42)
d=active();out=d/'outputs';cfg=json.load(open(d/'plan.json'));P={k:Path(v) for k,v in cfg['inputs'].items()};mode=sys.argv[1]
if mode in ['low','density','highscore','uniform']:
 args=get_args_parser().parse_args(['--device','cpu']);args.aux_loss=False
 backbone.is_main_process=lambda:False
 net,_,post=build_model(args)
 with torch.serialization.safe_globals([__import__('argparse').Namespace]):
  net.load_state_dict(torch.load(P['weights'],map_location='cpu',weights_only=True)['model'],strict=True)
 net.eval();prep=make_coco_transforms('val').transforms[-1]
def predict(im,a,b):
 x,_=resize(im,None,a,b);x,_=prep(x,None);t=time.monotonic()
 result=post['bbox'](net([x]),torch.tensor([[im.height,im.width]]))[0]
 return torch.column_stack([result['scores'],result['labels'].float(),result['boxes']]),x.shape,time.monotonic()-t
gt=COCO(str(P['ann']));pred=[];ids=[];buf=[];count=0;covered=0
if 'low' in P:low=torch.from_numpy(np.load(P['low']/'raw.npy'))
with torch.inference_mode():
 for j,r in enumerate(json.load(open(P['ids']))[:cfg['parameters']['n']]):
  idx=r['id'];ids.append(idx);w,h=r['width'],r['height'];scale=torch.tensor([w,h]*2)
  if mode.startswith('base') or mode=='full':
   a=torch.from_numpy(np.load(P['part1' if j<8 else 'part2']/f'{j:03}.npy')[-1])
   score,cl=a[:,:92].softmax(-1)[:,:91].max(-1);z=torch.column_stack((score,cl.float(),box_convert(a[:,92:],'cxcywh','xyxy')*scale))
   emit('original',step=j,image=idx)
  else:
   im=Image.open(P['images']/r['file_name']).convert('RGB')
   if mode=='low':
    z,shape,t=predict(im,480,800);buf.append(z.numpy())
    emit('low',step=j,image=idx,shape=shape,seconds=t)
   else:
    iw,ih=round(5*w/9),round(5*h/9);wins=[(x,y,x+iw,y+ih) for y in [0,h-ih] for x in [0,w-iw]]
    g=low[j];cx,cy=((g[:,2:4]+g[:,4:])/2).T
    values=[]
    for x,y,u,v in wins:
     s=g[(cx>=x)&(cx<u)&(cy>=y)&(cy<v),0]
     values.append(int((s>=.1).sum()) if mode=='density' else float(s.max()) if len(s) else 0)
    pick=j%4 if mode=='uniform' else max([(idx+t)%4 for t in range(4)],key=lambda k:values[k])
    x,y,u,v=wins[pick];crop,shape,t=predict(im.crop(wins[pick]),640,1067)
    buf.append(crop.numpy().copy());crop[:,2:]+=torch.tensor([x,y,x,y])
    z=torch.cat((g,crop));emit('crop',step=j,image=idx,window=wins[pick],choice=pick,values=values,shape=shape,seconds=t)
  if mode.startswith('base'):k=torch.arange(100)
  else:k=batched_nms(z[:,2:]+max(w,h),z[:,0],z[:,1].long(),.7)[:100]
  z=z[k];anns=[a for a in gt.imgToAnns[idx] if not a.get('iscrowd') and a['area']>0]
  target=box_convert(torch.tensor([a['bbox'] for a in anns]).reshape(-1,4).float(),'xywh','xyxy')
  y=torch.tensor([a['category_id'] for a in anns])
  io=box_iou(z[:,2:],target);valid=(io>=.5)&(z[:,1,None]==y)
  left,right=linear_sum_assignment(((101+io)*valid).numpy(),maximize=True)
  hits=int(valid[left,right].sum());count+=len(y);covered+=hits;emit('kept',step=j,image=idx,slots=k,n=len(y),hit=hits)
  for p,c,b in zip(z[:,0],z[:,1],box_convert(z[:,2:],'xyxy','xywh')):pred.append(dict(image_id=idx,category_id=int(c),score=float(p),bbox=b.tolist()))
if buf:np.save(out/'raw.npy',np.stack(buf))
e=COCOeval(gt,gt.loadRes(pred),'bbox');e.params.imgIds=ids;e.evaluate();e.accumulate();e.summarize()
result=dict(AP=e.stats[0],APS=e.stats[3],APL=e.stats[5],AR=e.stats[8],hit=covered,n=count)
(out/'summary.json').write_text(json.dumps(result));print(result)
