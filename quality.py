from screen import *
from util.box_ops import generalized_box_iou as giou,box_cxcywh_to_xyxy as xy,box_xyxy_to_cxcywh as cx
from torch.nn.functional import binary_cross_entropy_with_logits as bce
torch.set_num_threads(1)
gt=COCO(str(P['subset']));rows=gt.dataset['images'][:128]+gt.dataset['images'][512:]
labels=torch.tensor(sorted(gt.cats));lookup={int(c):j for j,c in enumerate(labels)}
def sample(i):
 r=rows[i];t=np.load(P['rtcache']/f'train{i}.npz');l,b=torch.tensor(t['a']),torch.tensor(t['b'])
 if i>=128:return l,b
 ann=[a for a in gt.imgToAnns[r['id']] if not a['iscrowd'] and a['area']>0]
 y=torch.tensor([lookup[a['category_id']] for a in ann],dtype=torch.long)
 g=cx((box_convert(torch.tensor([a['bbox'] for a in ann]).float().reshape(-1,4),'xywh','xyxy')/torch.tensor([r['width'],r['height']]*2)).clamp(0,1))
 p=l.sigmoid()[:,y]
 cls=-.25*(1-p)**2*torch.log(p+1e-8)+.75*p**2*torch.log(1-p+1e-8)
 cost=2*cls+5*torch.cdist(b,g,p=1)-2*giou(xy(b),xy(g))
 _,k=linear_sum_assignment(cost.T.numpy())
 iou=box_iou(xy(b[k]),xy(g)).diag()
 return l,k,y,iou
v=torch.zeros(2,80,requires_grad=True);opt=torch.optim.AdamW([v],lr=.003,weight_decay=.0001)
def forward(l):return l*v[0].exp()+v[1]
def objective(i,j):
 l,k,y,s=sample(i);a=forward(l);p=a.sigmoid();zero=torch.zeros_like(a)
 q=p[k,y];tar=s
 if mode.startswith('Q'):
  alpha,beta={'Q10':(1,0),'Q11':(1,.25),'Q00':(.75,0),'Q01':(.75,.25)}[mode]
  tar=s**alpha*q.detach()**beta
 weight=.75*p**2
 pos=torch.ones_like(q)
 if mode in ('focal','double'):tar=torch.ones_like(s);pos=.25*(1-q)**2
 if mode=='qfl':weight=p**2;pos=(s-q).abs()**2
 if mode=='vfl':pos=s
 target=zero.clone();target[k,y]=tar;weight=weight.clone();weight[k,y]=pos
 emit('targets',step=j,index=int(i),slots=k,labels=y,quality=s,prob=q.detach(),target=tar,weights=pos.detach())
 return (bce(a,target,reduction='none')*weight).sum(),len(k)
if mode!='baselineRT':
 hist=[]
 for j,ix in enumerate(np.random.default_rng(42).permutation(128).reshape(32,4)):
  opt.zero_grad();items=[objective(i,j) for i in ix];loss=sum(x for x,n in items)/max(sum(n for x,n in items),1)*(2 if mode=='double' else 1)
  loss.backward();grad=v.grad.clone();norm=torch.nn.utils.clip_grad_norm_([v],.1,error_if_nonfinite=True);opt.step()
  hist.append(torch.stack([grad,v.grad,v.detach(),opt.state[v]['exp_avg'],opt.state[v]['exp_avg_sq']]))
  emit('step',step=j,loss=float(loss.detach()),norm=float(norm),images=ix)
 pack('history',steps=torch.stack(hist))
zs=[]
with torch.no_grad():
 for i in range(128,256):
  l,b=sample(i);r=rows[i];s,k=forward(l).sigmoid().flatten().topk(300);z=torch.column_stack((s,labels[k%80],xy(b[k//80])*torch.tensor([r['width'],r['height']]*2)))
  zs.append(z)
  if i%32==31:pack('pred'+str(i//32),z=torch.stack(zs[-32:]))
save(evaluate(rows[128:],zs,gt))
