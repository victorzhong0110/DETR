from screen import *
from transformers import RTDetrForObjectDetection
from torchvision.transforms.functional import to_tensor
torch.set_num_threads(2)
modelrt=RTDetrForObjectDetection.from_pretrained(str(P['rt']),local_files_only=True).eval()
ann=json.load(open(P['subset']));labels=torch.tensor(sorted(c['id'] for c in ann['categories']))
assert len(labels)==modelrt.config.num_labels==80
dest=Path('../data/rth');dest.mkdir(exist_ok=True)
val=json.load(open(P['ids']))[:64];tr=ann['images'][:128]+ann['images'][512:]
with torch.no_grad():
 for group,ls in [('val',val),('train',tr)]:
  raw=[];zs=[]
  for j,r in enumerate(ls):
   im=Image.open(P[group]/r['file_name']).convert('RGB');w,h=im.size
   inp=to_tensor(im.resize((640,640),Image.Resampling.BILINEAR))[None]
   t=time.monotonic();b=modelrt(pixel_values=inp)
   a=b.logits[0];bb=b.pred_boxes[0];assert a.shape==(300,80)
   v,k=a.sigmoid().flatten().topk(300)
   z=torch.column_stack([v,labels[k%80],box_convert(bb[k//80],'cxcywh','xyxy')*torch.tensor([w,h]*2)])
   zs.append(z);raw.append(z)
   f=dest/f'{group}{j}.npz';np.savez(f,a=a,b=bb)
   emit('rt',step=j,group=group,image=r['id'],shape=list(inp.shape),digest=hashlib.sha256(f.read_bytes()).hexdigest(),seconds=time.monotonic()-t)
   if len(raw)==32:pack(group+str(j//32),z=torch.stack(raw));raw=[]
  if group=='val':
   res=evaluate(val,zs,COCO(str(P['ann'])));(out/'val.json').write_text(json.dumps(res))
 save(res)
