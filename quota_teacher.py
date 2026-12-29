from screen import *
from util.box_ops import generalized_box_iou as giou,box_cxcywh_to_xyxy as xy,box_xyxy_to_cxcywh as cx
import torch.nn.functional as F
torch.set_num_threads(1)
gt=COCO(str(P['subset']));rows=gt.dataset['images'][:128]+gt.dataset['images'][512:]
rng=np.random.default_rng(42);order=rng.permutation(128);hider=np.random.default_rng(42)
def load(i):
 r=rows[i];a=[x for x in gt.imgToAnns[r['id']] if not x['iscrowd'] and x['area']>0]
 y=torch.tensor([x['category_id'] for x in a],dtype=torch.long)
 g=cx((box_convert(torch.tensor([x['bbox'] for x in a]).float().reshape(-1,4),'xywh','xyxy')/torch.tensor([r['width'],r['height']]*2)).clamp(0,1))
 t=np.load(P['features']/f'{i}.npz')
 return torch.tensor(t['a']),torch.tensor(t['b']),g,y
data=[load(i) for i in range(256)]
def match(l,b,g,y):
 cost=5*torch.cdist(b,g,p=1)-2*giou(xy(b),xy(g))-l.softmax(1)[:,y]
 t,k=linear_sum_assignment(cost.detach().T.numpy())
 assert len(t)==len(y)
 return torch.tensor(k),cost.detach()
def ious(b,g):return box_iou(xy(b),xy(g))
def ce(l,k,y,weights=None,ignore=None):
 t=torch.full((len(l),),91);t[k]=y
 w=torch.full((len(l),),.1);w[k]=1 if weights is None else weights
 if ignore is not None:w[ignore&(t==91)]=0
 return (F.cross_entropy(l,t,reduction='none')*w).sum()/w.sum()
def reg(b,k,g):return 5*F.l1_loss(b[k],g,reduction='none').sum(1).mean()+2*(1-giou(xy(b[k]),xy(g)).diag().mean()) if len(g) else b.sum()*0
def apply(a,b,v):return a+v[:92],(torch.logit(b.clamp(1.e-7,1-1.e-7))+v[92:]).sigmoid()
def probe(v,tag):
 zs=[];third=[]
 for i in range(128,256):
  a,b,g,y=data[i];r=rows[i];wh=torch.tensor([r['width'],r['height']]*2)
  l,b=apply(a,b,v.detach())
  zs.append(decode(l[-1],b[-1],wh));third.append(decode(l[0],b[0],wh))
 pack(tag,z=torch.stack(zs),third=torch.stack(third))
 return evaluate(rows[128:],zs,gt)
v=torch.zeros(96,requires_grad=True);u=torch.zeros_like(v,requires_grad=True)
opt=torch.optim.AdamW([v,u],lr=.003,weight_decay=.0001)
stat=dict(switch=0,eligible=0,retained=0,takeover=0,lost=0,conflict=0,auxpos=0,hidden=0,teach=0)
draw=np.random.default_rng(cfg['seed'])
ref={x['step']:x for p in P['reference'].glob('events*.jsonl') for x in map(json.loads,p.open()) if x['phase']=='teacher'}
mode='teachRand'
dist=mode in ['teachAll','teachBest','teachRand','noTeacher']
aux=mode in ['dual','isolated','private','k5']
stable=mode in ['free','persist','randpersist'];prior={};budget={}
if mode=='randpersist':
 for e in map(json.loads,next(P['persist'].glob('events-*.jsonl')).read_text().splitlines()):
  if e['phase']=='quota':budget[e['step']]=e['count']
seen=0
states=[]
for step in range(32):
 opt.zero_grad();batch=order[step*4:step*4+4];loss=[];side=[];teachers=[]
 if stable:
  # Monitor fixed training images at each checkpoint, before this step.
  cand=[];held=[]
  for j in range(32):
   a,b,g,y=data[j];l,b=apply(a[-1],b[-1],v.detach());k,c=match(l,b,g,y)
   if j in prior and not torch.equal(prior[j],k):
    prev=prior[j];ix=prev!=k;col=torch.arange(len(k));gap=float((c[prev,col]-c[k,col]).sum()/ix.sum())
    io=ious(b,g);old=io[prev,col]>=.5;new=io[k,col]>=.5
    stat['switch']+=int(ix.sum());stat['takeover']+=int((ix&new&~old).sum());stat['lost']+=int((ix&old&~new).sum())
    cand.append((j,gap));emit('switch',step=step,image=j,old=prev,new=k,gap=gap)
   held.append(k)
  if mode=='persist':keep=[j for j,diff in cand if diff<=.13517]
  elif mode=='randpersist':keep=rng.choice([j for j,diff in cand],min(len(cand),budget[step]),replace=False).tolist()
  else:keep=[]
  stat['retained']+=len(keep);stat['eligible']+=len(cand)
  emit('quota',step=step,count=len(keep),keep=keep,available=len(cand))
  prior={j:(prior[j] if j in keep else k) for j,k in enumerate(held)}
 for i in batch:
  a,box,g,y=data[i];l,b=apply(a[-1],box[-1],v);ig=None
  if mode in ['missing','ignore']:
   num=round((seen+len(y))*.1)-round(seen*.1);seen+=len(y)
   hide=hider.choice(len(y),num,replace=False);visible=torch.ones(len(y),dtype=torch.bool);visible[hide]=False
   if mode=='ignore':ig=(ious(b.detach(),g[~visible])>=.5).any(1)
   stat['hidden']+=num;emit('hide',step=step,index=int(i),hidden=hide,ignored_candidates=ig)
   g=g[visible];y=y[visible]
  k,c=match(l,b,g,y)
  if stable and i in prior:k=prior[i]
  main=ce(l,k,y,ignore=ig)+reg(b,k,g)
  if aux:
   # Cloned isolated query group has the same cached hidden states in eval mode.
   al,ab=apply(a[-1],box[-1],u if mode=='private' else v)
   _,cost=match(al,ab,g,y)
   targets,slots=linear_sum_assignment(cost.repeat_interleave(5,dim=1).T.numpy())
   t=torch.tensor(targets)//5;s=torch.tensor(slots)
   wt=1/torch.bincount(t,minlength=len(y))[t].float()
   alt=ce(al,s,y[t],wt)
   if len(s):alt=alt+((5*(ab[s]-g[t]).abs().sum(1)+2*(1-giou(xy(ab[s]),xy(g[t])).diag()))*wt).sum()/len(y)
   stat['conflict']+=int((~torch.isin(s,k)).sum());stat['auxpos']+=len(s)
   emit('aux',step=step,index=int(i),slots=s,target=t,weight=wt)
   if mode=='k5':main=alt
   else:side.append(alt)
  if dist:
   L,B=apply(a[0],box[0],v);kk,_=match(L,B,g,y);main=main+ce(L,kk,y)+reg(B,kk,g)
   for h in range(len(y)):
    better=bool(ious(b[k[h:h+1]],g[h:h+1])[0,0]>ious(B[kk[h:h+1]],g[h:h+1])[0,0])
    area=float(g[h,2:].prod()*rows[i]['height']*rows[i]['width'])
    teachers.append((int(i),h,int(area>=1024)+int(area>=9216),better,(B[kk[h]]-b[k[h]].detach()).abs().sum()))
  loss.append(main);emit('pair',step=step,index=int(i),match=k,loss=float(main.detach()))
 total=torch.stack(loss).mean()
 if side:
  more=torch.stack(side).mean();x=torch.autograd.grad(total,v,retain_graph=True)[0];z=torch.autograd.grad(more,u if mode=='private' else v,retain_graph=True)[0]
  emit('auxgrad',step=step,primary=x,secondary=z,cosine=float(F.cosine_similarity(x,z,dim=0)),shared=mode!='private')
  total=total+more
 if dist:
  chosen=[]
  for scale in range(3):
   pool=[j for j,t in enumerate(teachers) if t[2]==scale];best=[j for j in pool if teachers[j][3]]
   row=ref[step]
   assert [list(t[:3]) for t in teachers]==[t[:3] for t in row['items']]
   n=sum(row['items'][j][2]==scale for j in row['chosen'])
   sample=draw.choice(pool,n,replace=False).tolist()
   emit('quota_match',step=step,area=scale,count=n,selected=sample)
   chosen+=sample
  if chosen:total=total+torch.stack([teachers[j][-1] for j in chosen]).mean()
  emit('teacher',step=step,items=[t[:4] for t in teachers],chosen=chosen);stat['teach']+=len(chosen)
 total.backward();grad=v.grad.clone();norm=torch.nn.utils.clip_grad_norm_([v,u] if mode!='private' else [v],.1,error_if_nonfinite=True)
 if mode=='private':torch.nn.utils.clip_grad_norm_([u],.1,error_if_nonfinite=True)
 opt.step()
 emit('step',step=step,batch=batch,loss=float(total.detach()),norm=float(norm),state_row=step)
 states.append(torch.stack([grad,v.grad,v.detach(),opt.state[v]['exp_avg'],opt.state[v]['exp_avg_sq']]+([u.detach(),u.grad,opt.state[u]['exp_avg'],opt.state[u]['exp_avg_sq']] if mode=='private' else [])))
assert stat['teach']==sum(len(x['chosen']) for x in ref.values())
pack('states',steps=torch.stack(states))
result=probe(v,'probe');result.update(stat);save(result)
