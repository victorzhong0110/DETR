from screen import *
rows=json.load(open(P['ids']))[:64]
if mode=='windows':
 net=model();raw=[]
 with torch.no_grad():
  for j,r in enumerate(rows):
   im=Image.open(P['pics']/r['file_name']).convert('RGB');w,h=im.size;iw,ih=round(5*w/9),round(5*h/9);arr=[]
   for k,win in enumerate([(0,0,w,h)]+[(x,y,x+iw,y+ih) for y in [0,h-ih] for x in [0,w-iw]]):
    t=time.monotonic();x,y,u,v=win
    a=prep(im.crop(win),640,1067) if k else prep(im,480,800)
    b=net([a]);z=decode(b['pred_logits'][0],b['pred_boxes'][0],torch.tensor([u-x,v-y]*2));z[:,2:]+=torch.tensor([x,y]*2)
    arr.append(z);emit('view',step=j,image=r['id'],k=k,window=win,shape=list(a.shape),seconds=time.monotonic()-t)
   raw.append(torch.stack(arr))
   if len(raw)==16:pack('views'+str(j//16),z=torch.stack(raw));raw=[]
 save(dict(images=64,views=320))
else:
 zs=[]
 for j,r in enumerate(rows):
  if j%16==0:raw=torch.tensor(unpack(P['cache']/('views'+str(j//16)))['z'])
  a=raw[j%16];z=a[0];w,h=r['width'],r['height'];iw,ih=round(5*w/9),round(5*h/9)
  cx,cy=((z[:,2:4]+z[:,4:])/2).T;values=[]
  for y in [0,h-ih]:
   for x in [0,w-iw]:
    s=z[(cx>=x)&(cx<x+iw)&(cy>=y)&(cy<y+ih),0]
    values.append(float(s.max()) if mode=='highest' and len(s) else int((s>=.1).sum()))
  k=j%4 if mode=='rotate' else max([(r['id']+t)%4 for t in range(4)],key=lambda i:values[i])
  use={'allfour':[0,1,2,3,4],'lower':[0]}.get(mode,[0,k+1])
  z=a[use].flatten(0,1);kept=batched_nms(z[:,2:]+max(w,h),z[:,0],z[:,1].long(),.7)[:100];zs.append(z[kept])
  emit('choice',step=j,views=use,values=values,kept=kept)
 save(evaluate(rows,zs,COCO(str(P['ann']))))
