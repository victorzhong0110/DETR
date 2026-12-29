import time,json,sys
import numpy as np,torch
from pathlib import Path
from PIL import Image
from main import get_args_parser
from models import build_model,backbone
from datasets.coco import make_coco_transforms
from experiment_log import active,emit
d=active();cfg=json.load(open(d/'plan.json'));out=d/'outputs';p=cfg['parameters'];train=sys.argv[1]=='train'
import os,experiment_log
j=int(os.environ["WORKER"]);experiment_log.RANK=j
length=(p["b"]-p["a"])//p["workers"]
p["a"]+=j*length;p["b"]=p["a"]+length
torch.set_num_threads(p['threads']);torch.manual_seed(42)
backbone.is_main_process=lambda:False
args=get_args_parser().parse_args(['--device','cpu']);args.aux_loss=False
net,_,post=build_model(args)
with torch.serialization.safe_globals([__import__('argparse').Namespace]):
 net.load_state_dict(torch.load(cfg['inputs']['weights'],map_location='cpu',weights_only=True)['model'],strict=True)
net.eval();transform=make_coco_transforms('val')
if train:
 h=[];net.class_embed.register_forward_pre_hook(lambda m,a:h.append(a[0][-1,0].clone()))
buf=[];hs=[]
with torch.inference_mode():
 for j in range(p['a'],p['b']):
  f=Path(cfg['inputs'][str(j)]);im=Image.open(f).convert('RGB');x,_=transform(im,None)
  t=time.monotonic();v=net([x]);elapsed=time.monotonic()-t
  if train:
   u=torch.cat([v['pred_logits'][0],v['pred_boxes'][0]],1)
   z=h.pop()
   if j<32 or j>=512:
    hs.append(z.numpy())
    if len(hs)==5 or j in [31,639]:
     np.save(out/f'hidden-{j+1-len(hs):04}.npy',np.stack(hs));hs=[]
  else:
   y=post['bbox'](v,torch.tensor([[im.height,im.width]]))[0]
   u=torch.column_stack((y['scores'],y['labels'].float(),y['boxes']))
  assert u.isfinite().all() and u.shape==(100,96 if train else 6)
  buf.append(u.numpy())
  if len(buf)==(16 if train else 50) or j==p['b']-1:
   np.save(out/f'output-{j+1-len(buf):04}.npy',np.stack(buf));buf=[]
  emit('frozen',step=j,image=int(f.stem),size=im.size,tensor=x.shape,seconds=elapsed)
  if j%50==0:print(j,elapsed)
