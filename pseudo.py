from screen import *
from util.box_ops import generalized_box_iou
torch.set_num_threads(1)
rows=json.load(open(P['ids']))[:64]
teacher=torch.tensor(np.concatenate([unpack(P['rt0'].parent/f'val{i}')['z'] for i in range(2)]))[:,:100]
student=torch.tensor(unpack(P['ref']/'orig')['z'])
if mode=='budgetRT':
 save(evaluate(rows,list(teacher),COCO(str(P['ann']))));sys.exit()
if mode=='mixture':
 # Teacher-student agreement cost without annotations, fit by EM on all 6400 pairs
 costs=[]
 for i,(t,s,r) in enumerate(zip(teacher,student,rows)):
  wh=torch.tensor([r['width'],r['height']]*2)
  c=5*torch.cdist(t[:,2:]/wh,s[:,2:]/wh,p=1)-2*generalized_box_iou(t[:,2:],s[:,2:])-s[:,0][None]*(t[:,1,None]==s[:,1])
  _,k=linear_sum_assignment(c.numpy());costs.extend(c[torch.arange(100),k].tolist())
  emit('match',step=i,assignment=k,cost=costs[-100:])
 x=np.array(costs)[:,None];u=np.quantile(x,[.2,.8]);v=np.ones(2);p=np.full(2,.5)
 for j in range(60):
  prob=p*np.exp(-.5*(x-u)**2/v)/np.sqrt(v);q=prob/prob.sum(1,keepdims=True);p=q.mean(0);u=(q*x).sum(0)/q.sum(0);v=np.maximum(1e-5,(q*(x-u)**2).sum(0)/q.sum(0))
  emit('em',step=j,weight=p,mean=u,variance=v)
 keep=torch.tensor((q[:,u.argmin()]>=.5).reshape(64,100))
else:keep=teacher[:,:,0]>=int(mode[-1])*.1
pack('keep',mask=keep)
for i,z in enumerate(keep):emit('selected',step=i,image=rows[i]['id'],indices=torch.where(z)[0])
gt=COCO(str(P['ann']))
def audit(mask,phase):
 n=hit=total=small=hs=0
 for i,(r,tt) in enumerate(zip(rows,teacher)):
  a=[x for x in gt.imgToAnns[r['id']] if not x['iscrowd'] and x['area']>0]
  b=box_convert(torch.tensor([x['bbox'] for x in a]).float().reshape(-1,4),'xywh','xyxy')
  y=torch.tensor([x['category_id'] for x in a]);sz=torch.tensor([x['area']<1024 for x in a],dtype=torch.bool)
  t=tt[mask[i]];used=torch.zeros(len(y),dtype=torch.bool)
  for z,io in zip(t,box_iou(t[:,2:],b)):
   valid=(y==z[1])&~used&(io>=.5)
   if valid.any():used[torch.argmax(io*valid)]=True
  n+=len(t);total+=len(y);hit+=int(used.sum());small+=int(sz.sum());hs+=int((sz&used).sum())
  emit(phase,step=i,n=len(t),matched=torch.where(used)[0],small=sz)
 return dict(kept=n,tp=hit,total=total,small=small,smallHit=hs,precision=hit/max(n,1),recall=hit/total)
res=audit(keep,'audit')
if mode=='mixture':
 gen=torch.Generator().manual_seed(42)
 for name in ['cut2','cut4','cut6']:
  mask=torch.tensor(unpack(P[name]/'keep')['mask']);ma=torch.zeros_like(mask);mb=ma.clone()
  for i,row in enumerate(teacher):
   for c in row[:,1].unique():
    x,y=[torch.where(q[i]&(row[:,1]==c))[0] for q in (keep,mask)]
    n=min(len(x),len(y))
    for z,a in [(x,ma),(y,mb)]:a[i,z[torch.randperm(len(z),generator=gen)[:n]]]=True
  pack(name,left=ma,right=mb);res[name]=[audit(ma,name+'Mix'),audit(mb,name+'Score')]
save(res)
