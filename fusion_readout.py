from screen import *
torch.set_num_threads(1)
gt=COCO(str(P['subset']));rows=gt.dataset['images'][512:]
arms=cfg['parameters']['arms'];results={}
for name in arms:
 path=P[name]
 v=torch.tensor(unpack(path/'history')['states'][-1,2])
 z=torch.tensor(unpack(path/'probe32')['z'])
 metrics=json.load(open(path/'summary.json'))['32']
 samples=[[],[],[]];pred=[];allg=[];gain=[]
 for j,(r,zz) in enumerate(zip(rows,z,strict=True)):
  for p,c,b in zip(zz[:,0],zz[:,1],box_convert(zz[:,2:],'xyxy','xywh')):
   pred.append(dict(image_id=r['id'],category_id=int(c),bbox=b.tolist(),score=float(p)))
  t=np.load(P['features']/f'{128+j}.npz')
  x,y=torch.tensor(t['c5']),torch.tensor(t['c4'])
  assert x.shape==y.shape
  g=torch.full_like(x[:,:,0],.5)
  if name in ('scalar','gate','meanGate','shuffle'):
   g=(v[256]+v[257]*x.square().mean(2).sqrt()+v[258]*y.square().mean(2).sqrt()).sigmoid()
   if name=='meanGate':g=g.mean().expand_as(g)
   if name=='shuffle':g=g[torch.randperm(len(g),generator=torch.Generator().manual_seed(42+128+j))]
  rel=float((g[:,:,None]*y*v[:256]).norm()/x.norm())
  gain.append(rel);allg.extend(g.flatten().tolist())
  h,w=cfg['parameters']['shapes'][j];h=(h+31)//32;w=(w+31)//32
  assert h*w==len(g)
  per=[]
  for a in gt.imgToAnns[r['id']]:
   if a['iscrowd'] or a['area']<=0:continue
   u,b,d,e=a['bbox'];ix=min(w-1,int((u+d/2)*w/r['width']));iy=min(h-1,int((b+e/2)*h/r['height']))
   group=int(a['area']>=1024)+int(a['area']>=9216)
   val=float(g[iy*w+ix]);samples[group].append(val);per.append([a['id'],group,ix,iy,val])
  emit('gate',arm=name,step=j,ratio=rel,values=g,centers=per)
 ev=COCOeval(gt,gt.loadRes(pred),'bbox');ev.params.imgIds=[r['id'] for r in rows];ev.evaluate();ev.accumulate();ev.summarize()
 assert abs(metrics['AP']-100*ev.stats[0])<1e-8
 results[name]=dict(AP=metrics['AP'],AP50=100*ev.stats[1],AP75=metrics['AP75'],APS=metrics['APS'],relativeNorm=np.mean(gain),sd=np.std(allg),center=[(len(s),np.mean(s)) for s in samples])
save(results)
