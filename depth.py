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
net=model();tr=net.transformer;dec=tr.decoder
isfusion=mode in ['c5','fixed','scalar','gate','meanGate','shuffle']
# independent scalar gain per projected channel, zero initial increment
v=torch.zeros(256+3+96,requires_grad=True);opt=torch.optim.AdamW([v],lr=.003,weight_decay=.0001)
def predict(i,training):
 t=np.load(P['features']/f'{i}.npz');pos=torch.tensor(t['pos']);mem=torch.tensor(t['mem']);mask=torch.zeros(1,len(pos),dtype=torch.bool);q=net.query_embed.weight[:,None]
 if isfusion or mode=='enc0':
  x=torch.tensor(t['c5']);y=torch.tensor(t['c4'])
  if mode not in ('c5','enc0'):
   a=v[256]
   if mode in ['gate','meanGate','shuffle']:
    a=a+v[257]*x.square().mean(2,keepdim=True).sqrt()+v[258]*y.square().mean(2,keepdim=True).sqrt()
   mix=.5 if mode=='fixed' else a.sigmoid()
   if mode=='meanGate':mix=mix.mean()
   if mode=='shuffle':mix=mix[torch.randperm(len(mix),generator=torch.Generator().manual_seed(42+int(i)))]
   x=x+mix*y*v[:256]
   mem=tr.encoder(x,src_key_padding_mask=mask,pos=pos)
  elif mode=='enc0':mem=x
 dec.train(training and mode=='drop')
 h=torch.zeros_like(q);hs=[]
 for layer in dec.layers[:2 if mode=='dec2' else 6]:
  h=layer(h,mem,memory_key_padding_mask=mask,pos=pos,query_pos=q)
  hs.append(dec.norm(h)[:,0])
 a=torch.stack(hs)
 return apply(net.class_embed(a),net.bbox_embed(a).sigmoid(),v[-96:])
@torch.no_grad()
def test(step):
 zs=[];n=128 if step==32 else 32
 for i in range(128,128+n):
  r=rows[i];l,b=predict(i,False)
  if step==0 and mode not in ['dec2','enc0']:
   err=max(float((l[-1]-data[i][0][-1]).abs().max()),float((b[-1]-data[i][1][-1]).abs().max()))
   assert err<1.e-5,err
  zs.append(decode(l[-1],b[-1],torch.tensor([r['width'],r['height']]*2)))
 pack('probe'+str(step),z=torch.stack(zs))
 return evaluate(rows[128:128+n],zs,gt)
curve={0:test(0)};history=[]
for j in range(32):
 opt.zero_grad();losses=[]
 for i in order[j*4:j*4+4]:
  _,_,g,y=data[i];l,b=predict(i,True);loss=[]
  for d in range(len(l)):
   k,_=match(l[d],b[d],g,y);loss.append(ce(l[d],k,y)+reg(b[d],k,g))
  obj=loss[-1]+torch.stack(loss[:-1]).mean()
  (obj/4).backward();losses.append(float(obj.detach()))
 grad=v.grad.clone();norm=torch.nn.utils.clip_grad_norm_([v],.1,error_if_nonfinite=True);opt.step()
 history.append(torch.stack([grad,v.grad,v.detach(),opt.state[v]['exp_avg'],opt.state[v]['exp_avg_sq']]))
 emit('step',step=j+1,index=order[j*4:j*4+4],loss=losses,norm=float(norm))
 if j+1 in [5,11,21,32]:curve[j+1]=test(j+1)
pack('history',states=torch.stack(history))
save(curve)
