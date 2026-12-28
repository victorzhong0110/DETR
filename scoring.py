import sys,json
from pathlib import Path
import numpy as np,torch
from scipy.special import expit,logit,softmax
from experiment_log import active,emit
out=active()/'outputs'
cfg=json.load(open(active()/'plan.json'));P={k:Path(v) for k,v in cfg['inputs'].items()}
seed=cfg['seed'];mode=sys.argv[1];torch.set_num_threads(1)
def save(obj): (out/'summary.json').open('x').write(json.dumps(obj,ensure_ascii=False,indent=2))
def loadarrays(stem):
 for key,path in P.items():
  if key.startswith('cache'):
   for f in path.glob(stem+'-*.npy'):
    a=np.load(f);idx=int(f.stem.split('-')[1])
    for j,r in enumerate(a):yield idx+j,r
def metric(score,target,valid):
 v=score[valid];t=target[valid];binid=np.minimum(9,(v*10).astype(int))
 return dict(ece=float(abs(np.bincount(binid,weights=v-t,minlength=10)).sum()/len(t)),bce=float(np.mean(-np.log(np.maximum(1e-300,np.where(t,v,1-v))))),count=len(v))
def label(b,c,s,anns):
 target=np.zeros(len(b));valid=np.ones(len(b),bool)
 box=np.array([a['bbox'] for a in anns],float).reshape(-1,4);box[:,2:]+=box[:,:2]
 cl=np.array([a['category_id'] for a in anns]);crowd=np.array([bool(a['iscrowd']) for a in anns],bool)
 inter=np.maximum(0,np.minimum(b[:,None,2:],box[:,2:])-np.maximum(b[:,None,:2],box[:,:2])).prod(2)
 a=(b[:,2:]-b[:,:2]).prod(1)[:,None]
 ov=inter/np.maximum(1e-18,np.where(crowd,a,a+(box[:,2:]-box[:,:2]).prod(1)-inter))
 used=set()
 for k in np.argsort(-s,kind='stable'):
  ok=(ov[k]>=.5)&(cl==c[k]);reg=np.flatnonzero(ok&~crowd)
  avail=[j for j in reg if j not in used]
  if avail:used.add(max(avail,key=lambda j:ov[k,j]));target[k]=1
  elif not len(reg) and np.any(ok&crowd):valid[k]=False
 return target,valid
if mode=='labels':
 from collections import defaultdict
 tr=json.load(open(P['subset']));anns=defaultdict(list)
 for a in tr['annotations']:anns[a['image_id']].append(a)
 raw=dict(loadarrays('output'));assert sorted(raw)==list(range(640))
 rows=[]
 for j,r in enumerate(tr['images']):
  d=raw[j];s=softmax(d[:,:92],axis=1)[:,:91];c=s.argmax(1);s=s.max(1).astype(float)
  b=d[:,92:];b=np.c_[b[:,:2]-b[:,2:]/2,b[:,:2]+b[:,2:]/2]*([r['width'],r['height']]*2)
  t,v=label(b,c,s,anns[r['id']]);rows.append(np.column_stack([s,t,v]))
  emit('labels',step=j,image=r['id'],tp=int(t.sum()),valid=int(v.sum()))
 for j in [0,160,320,480]:np.save(out/f'samples-{j}.npy',np.stack(rows[j:j+160]))
 save(dict(images=len(rows),positive=int(np.stack(rows)[:,:,1].sum())))
elif mode=='fit':
 data=np.concatenate([np.load(P['data']/f'samples-{i}.npy') for i in (0,160,320,480)])
 vs=data[512:];s,t,v=vs.transpose(2,0,1);v=v.astype(bool)
 par=cfg['parameters'];affine=par['arm']=='affine'
 init=metric(s,t,v)
 rng=np.random.default_rng(seed);order=np.r_[rng.permutation(128),128+rng.permutation(384)]
 w=torch.zeros(2 if affine else 1,dtype=torch.float64,requires_grad=True)
 opt=torch.optim.AdamW([w],lr=.03,weight_decay=.0001)
 if 'restore' in P:
  z=json.load(open(P['restore']));assert z['step']==32 and z['arm']==par['arm']
  w.data.copy_(torch.tensor(z['weight'],dtype=torch.float64))
  opt.state[w]={k:torch.tensor(a,dtype=torch.float32 if k=='step' else torch.float64) for k,a in z['optimizer'].items()}
 def stats():
  a=w.detach().tolist();score=expit(np.exp(a[0])*logit(s)+(a[1] if affine else 0))
  return metric(score,t,v)
 emit('initial',weight=w.detach(),probe=stats(),baseline=init)
 for j in range(par['begin'],par['end']):
  ids=order[(j%2 if par['end']==8 else j)*4:][:4];batch=data[ids];x,y,m=batch.transpose(2,0,1);m=m.astype(bool)
  x=torch.from_numpy(logit(np.clip(x[m],1e-15,1-1e-15)));y=torch.from_numpy(y[m])
  opt.zero_grad();z=w[0].exp()*x+(w[1] if affine else 0)
  loss=torch.nn.functional.binary_cross_entropy_with_logits(z,y)
  assert loss.isfinite();loss.backward()
  grad=w.grad.clone();norm=torch.nn.utils.clip_grad_norm_([w],.1,error_if_nonfinite=True);opt.step()
  state={k:a.tolist() for k,a in opt.state[w].items()}
  emit('train',step=j+1,indices=ids,loss=loss.detach(),gradient=grad,clipped=w.grad,weight=w.detach(),optimizer=state)
  if j+1 in [8,32,128]:emit('probe',step=j+1,metrics=stats())
 result=dict(weight=w.detach().tolist(),optimizer=state,step=j+1,arm=par['arm'],baseline=init,probe=stats())
 save(result);print(result)
elif mode=='select':
 results={n:json.load(open(p)) for n,p in P.items() if n in ['affine','temp']}
 for n,r in results.items():emit('arm',name=n,summary=r)
 eligible=[n for n,r in results.items() if r['probe']['bce']<r['baseline']['bce'] and r['step']==128]
 assert eligible
 best=min(eligible,key=lambda n:results[n]['probe']['ece'])
 vals=np.load(P['samples']/ 'samples-480.npy')[32:];s,t,v=vals.transpose(2,0,1)
 threshold=float(np.sort(s[(v==1)&(t==0)])[::-1][64])
 save(dict(winner=best,threshold=threshold,results=results));print(best,threshold)
