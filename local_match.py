import json,sys
import torch,numpy as np
from pathlib import Path
from experiment_log import active,emit
from scipy.optimize import linear_sum_assignment
from util.box_ops import box_cxcywh_to_xyxy as xy,box_xyxy_to_cxcywh as cx,generalized_box_iou as giou
from collections import defaultdict
torch.set_num_threads(1);torch.manual_seed(42)
d=active();out=d/'outputs';mode=sys.argv[1];P={k:Path(v) for k,v in json.load(open(d/'plan.json'))['inputs'].items()}
raw={};hs={}
for k,p in P.items():
 if k.startswith('cache'):
  for label,table in [('hidden',hs),('output',raw)]:
   for f in p.glob(label+'-*.npy'):
    start=int(f.stem.split('-')[1])
    if start>=32 and start<512:continue
    for n,a in enumerate(np.load(f)):table[start+n]=torch.from_numpy(a)
tr=json.load(open(P['subset']));anns=defaultdict(list)
for a in tr['annotations']:
 if not a['iscrowd'] and a['area']>0:anns[a['image_id']].append(a)
with torch.serialization.safe_globals([__import__('argparse').Namespace]):
 state=torch.load(P['weights'],map_location='cpu',weights_only=True)['model']
W=torch.cat([state['class_embed.weight'],state['class_embed.bias'][:,None]],1)
weight=torch.ones(92);weight[-1]=.1
db={}
for j in list(range(32))+list(range(512,640)):
 r=tr['images'][j];a=anns[r['id']];y=torch.tensor([q['category_id'] for q in a],dtype=torch.long)
 b=torch.tensor([q['bbox'] for q in a],dtype=torch.float32).reshape(-1,4);b[:,2:]+=b[:,:2]
 g=cx((b/torch.tensor([r['width'],r['height']]*2)).clamp(0,1))
 boxes=raw[j][:,92:];L=torch.cdist(boxes,g,p=1);G=giou(xy(boxes),xy(g))
 db[j]=(y,5*L-2*G)
def forward(j,w):
 y,geo=db[j];z=torch.nn.functional.linear(hs[j],w[:,:-1],w[:,-1])
 cost=(geo-z.detach().softmax(-1)[:,y]).double().numpy()
 return z,cost
def solve(cost):
 i,j=linear_sum_assignment(cost)
 return dict(zip(map(int,j),map(int,i))),float(cost[i,j].sum())
def second(cost):
 best,v=solve(cost);opts=[]
 for j,i in best.items():
  cc=cost.copy();cc[i,j]=np.inf
  alt,new=solve(cc);opts.append((new-v,alt))
 if not opts:return best,best,None
 gap,alt=min(opts,key=lambda x:x[0]);return best,alt,gap/sum(best[j]!=k for j,k in alt.items())
def loss(indices,w,other=False):
 zs=[];ys=[];reg=0.;count=0;assignment=[]
 for j in indices:
  z,c=forward(j,w);match=sol[j][1] if other and j in eligible else solve(c)[0]
  target=torch.full((100,),91,dtype=torch.long);y,geo=db[j]
  for u,k in match.items():target[k]=y[u];reg+=float(geo[k,u]+2);count+=1
  zs.append(z);ys.append(target);assignment.append(match)
 ce=torch.nn.functional.cross_entropy(torch.cat(zs),torch.cat(ys),weight=weight)
 return ce+reg/max(1,count),assignment
sol={j:second(forward(j,W)[1]) for j in range(32)}
q=float(np.quantile([v[2] for v in sol.values() if v[2] is not None and v[2]>0],.25))
eligible={j for j,v in sol.items() if v[2] is not None and v[2]<=q}
emit('select',threshold=q,eligible=sorted(eligible),alternatives=sol)
rows=[]
for n in range(8):
 train=list(range(n*4,n*4+4));probe=list(range(512+16*n,528+16*n))
 w=W.clone().requires_grad_(True);opt=torch.optim.AdamW([w],lr=.0001,weight_decay=.0001)
 original,base=loss(train,w);alt,second_map=loss(train,w,True)
 l={'best':original,'swap':alt,'mix':(original+alt)/2}[mode]
 l.backward();grad=w.grad.detach().clone();norm=torch.nn.utils.clip_grad_norm_([w],.1,error_if_nonfinite=True)
 opt.step()
 with torch.no_grad():pre,old=loss(probe,W);post,new=loss(probe,w)
 assert torch.isfinite(post)
 np.save(out/f'state-{n}.npy',torch.stack([w.detach(),grad,w.grad,opt.state[w]['exp_avg'],opt.state[w]['exp_avg_sq']]).numpy())
 row=dict(before=pre.item(),after=post.item(),loss=l.item(),difference=(post-pre).item(),changed=len(eligible.intersection(train)))
 emit('one_step',step=n,train=train,probe=probe,baseline=base,alternative=second_map,old=old,new=new,gradient_norm=norm,adam_step=opt.state[w]['step'],**row);rows.append(row)
result=dict(mean=float(np.mean([r['difference'] for r in rows])),rows=rows,eligible=sorted(eligible),threshold=q)
(out/'summary.json').write_text(json.dumps(result));print(mode,result['mean'])
