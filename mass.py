from screen import *
from util.box_ops import generalized_box_iou as giou,box_cxcywh_to_xyxy as xy,box_xyxy_to_cxcywh as cx
import torch.nn.functional as F
torch.set_num_threads(1)
gt=COCO(str(P['subset']));rows=gt.dataset['images'][:128]+gt.dataset['images'][512:]
def load(i,r):
 an=[x for x in gt.imgToAnns[r['id']] if not x['iscrowd'] and x['area']>0]
 y=torch.tensor([x['category_id'] for x in an],dtype=torch.long)
 g=cx((box_convert(torch.tensor([x['bbox'] for x in an]).float().reshape(-1,4),'xywh','xyxy')/torch.tensor([r['width'],r['height']]*2)).clamp(0,1))
 t=np.load(P['features']/f'{i}.npz')
 return torch.tensor(t['a'][-1]),torch.tensor(t['b'][-1]),g,y,torch.tensor([x['area']<1024 for x in an],dtype=torch.bool)
data=[load(i,r) for i,r in enumerate(rows)]
def assign(i,v,log=False):
 a,b,g,y,small=data[i]
 l=a+v[:92];b=(torch.logit(b.clamp(1e-7,1-1e-7))+v[92:]).sigmoid()
 cost=5*torch.cdist(b,g,p=1)-2*giou(xy(b),xy(g))-(l.log_softmax(1) if log else l.softmax(1))[:,y]
 t,k=linear_sum_assignment(cost.detach().T.numpy())
 return l,b,g,y,small,torch.tensor(k),cost.detach()
if mode=='commonSwitch':
 states=torch.tensor(unpack(P['free']/'states')['steps'][:,2])
 last={};seen=set();groups=[];rng=np.random.default_rng(42)
 for step,v in enumerate([torch.zeros(96)]+list(states[:-1])):
  pool=[]
  for i in range(32):
   l,b,g,y,sm,k,c=assign(i,v)
   if i in last and not torch.equal(last[i],k):
    old=last[i];ix=old!=k;col=torch.arange(len(k));io=box_iou(xy(b),xy(g));delta=float((c[old,col]-c[k,col]).sum()/ix.sum())
    new=io[k,col]>=.5;before=io[old,col]>=.5
    pool.append([i,delta,int(ix.sum()),int((ix&new&~before).sum()),int((ix&before&~new).sum())])
    seen.add(i)
   last[i]=k
  groups.extend([[step]+p for p in pool]);emit('pool',step=step,items=pool)
 picks=[i for i,p in enumerate(groups) if p[2]<=.13517]
 draws=[rng.choice(len(groups),size=len(picks),replace=False).tolist() for _ in range(1000)]
 def measure(idx):return [sum(groups[i][k] for i in idx) for k in [3,4,5]]
 pack('draws',indices=np.array(draws),effects=np.array([measure(x) for x in draws]))
 save(dict(events=len(groups),images=len(seen),kept=len(picks),indices=picks,changed_takeover_lost=measure(picks),randomMean=np.mean([measure(x) for x in draws],axis=0).tolist(),batchesWithChoice=sum(0<sum(z[2]<=.13517 for z in groups if z[0]==s)<sum(z[0]==s for z in groups) for s in range(32))))
 sys.exit()
v=torch.zeros(96,requires_grad=True);opt=torch.optim.AdamW([v],lr=.003,weight_decay=.0001)
hist=[];flip=removed=total=0
for j,batch in enumerate(np.random.default_rng(42).permutation(128).reshape(32,4)):
 opt.zero_grad();losses=[];regs=[];counts=[]
 for i in batch:
  l,b,g,y,small,k,c=assign(i,v,mode=='logCost')
  base=assign(i,v)[5];flip+=int((k!=base).sum());total+=len(k)
  count=len(y);mult=min(int(mode[-1]) if mode in ('massK3','massK8') else 5,99//max(count,1))
  assert count<100
  if mode=='massK1':mult=1
  inds,slots=linear_sum_assignment(c.repeat_interleave(mult,dim=1).T.numpy())
  order=torch.tensor(inds)//mult;s=torch.tensor(slots);target=g[order]
  assert len(s)==mult*count
  t=torch.full((100,),91);t[s]=y[order]
  w=torch.full((100,),.1*(100-count)/(100-len(s)));w[s]=1/mult
  assert abs(float(w.sum())-(count+.1*(100-count)))<1e-4
  ce=F.cross_entropy(l,t,reduction='none')*w/w.sum()
  reg=(5*(b[s]-target).abs().sum(1)+2*(1-giou(xy(b[s]),xy(target)).diag()))/mult
  emit('mass',step=j,image=int(i),targets=order,slots=s,weight=w,original=k,mult=mult)
  losses.append(ce.sum());regs.append(reg.sum());counts.append(count)
 loss=torch.stack(losses).mean()+(sum(regs)/max(1,sum(counts)) if mode=='batchReg' else sum(a/max(1,n) for a,n in zip(regs,counts))/4)
 loss.backward();grad=v.grad.clone();norm=torch.nn.utils.clip_grad_norm_([v],.1,error_if_nonfinite=True);opt.step()
 hist.append(torch.stack([grad,v.grad,v.detach(),opt.state[v]['exp_avg'],opt.state[v]['exp_avg_sq']]))
 emit('step',step=j,batch=batch,loss=float(loss.detach()),norm=float(norm))
pack('history',steps=torch.stack(hist))
zs=[]
for i in range(128,256):
 l,b,*_=assign(i,v.detach());r=rows[i];zs.append(decode(l,b,torch.tensor([r['width'],r['height']]*2)))
pack('probe',z=torch.stack(zs))
res=evaluate(rows[128:],zs,gt);res.update(total=total)
if mode=='massK1':
 target=json.load(open(P['reference']))
 for k in ('AP','APS','AR'):assert abs(target[k]-res[k])<.001
save(res)
