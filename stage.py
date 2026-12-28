import json,hashlib,sys,subprocess,io,concurrent.futures
from pathlib import Path
from experiment_log import active,emit
out=active()/'outputs'
plan=json.loads((active()/'plan.json').read_text())
P={k:Path(v) for k,v in plan['inputs'].items()}
mode=sys.argv[1]
def save(name,obj): (out/name).open('x').write(json.dumps(obj,ensure_ascii=False)+'\n')
if mode=='select':
 d=json.loads(P['ann'].read_bytes())
 assert len(d['images'])==5000
 rows=sorted(d['images'],key=lambda x:(hashlib.sha256(f"detr-v1|42|{x['id']}".encode()).digest(),x['id']))
 save('split.json',[i['id'] for i in rows])
 for i in rows[:256]:emit('selection',image=i['id'],file=i['file_name'])
 save('images.json',rows[:256])
elif mode=='acquire':
 from PIL import Image
 dest=Path('../data/images')
 dest.mkdir(exist_ok=True)
 def get(i):
  name=i['file_name']
  path=dest/name
  log=[]
  for url in ['https://images.cocodataset.org/val2017/'+name,'https://huggingface.co/datasets/merve/coco/resolve/main/val2017/'+name,'https://s3.amazonaws.com/images.cocodataset.org/val2017/'+name]:
   if path.exists():break
   r=subprocess.run(['curl','-sfSL','--max-time','20',url],capture_output=True)
   log.append([url,r.returncode,r.stderr.decode()])
   if not r.returncode:
    try:
     im=Image.open(io.BytesIO(r.stdout));im.load()
     if im.size==(i['width'],i['height']):path.open('xb').write(r.stdout)
    except Exception as e: log.append(str(e))
  return dict(name=name,attempts=log,sha256=hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else None)
 with concurrent.futures.ThreadPoolExecutor(10) as ex:
  records=[]
  for r in ex.map(get,json.loads(P['list'].read_bytes())):
   emit('fetch',**r);records.append(r)
 save('manifest.json',records)
 print('Downloaded',sum(bool(r['sha256']) for r in records),flush=True)
 assert all(r['sha256'] for r in records)
elif mode in ['audit','interaction']:
 import re
 from decimal import Decimal as D
 src=re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',P['source'].read_text())
 # Cell order baseline, treatment, baseline with modifier, treatment with modifier
 rows={
 'S06.6.12':[13,44.1,45.6,45.9,45.6],'S06.6.24':[13,46.6,47.9,47.6,47.9],'S06.6.36':[13,47.1,48.0,48.0,48.0],
 'R32.1.AP50':[14,25.8,31.0],'R35.1+2':[14,33.66,35.00,38.47,38.85],
 'R53.1.Split.AI':[15,32.7,35.1],'R53.1.Split.VD':[15,28.9,29.3],
 'R53.A7.AI':[15,35.2,35.2],'R53.A7.VD':[15,29.6,29.6],'N18.S9':[15,33.4,33.8,34.1,34.5],
 'N53.5':[35,49.9,50.9,50.3,51.2],
 'N19.4':[34,60.61,59.19,61.40,62.56],'R31.3':[34,37.46,36.10,37.66,38.11],'N32.5':[34,56.1,57.4,59.9,58.1]}
 results={}
 for k,(n,*v) in rows.items():
  if (mode=='interaction')!=(n==34):continue
  section=src.split('### Q'+str(n)+'　')[1].split('<a name=')[0]
  present=[x for x in section.splitlines() if any(str(z) in x for z in v)]
  assert all(any(str(z) in x for x in present) for z in v),k
  x=list(map(lambda z:D(str(z)),v));diff=[x[j+1]-x[j] for j in range(0,len(x),2)]
  if len(diff)==2 and not k.startswith('S06'):diff.append(diff[1]-diff[0])
  results[k]=list(map(str,diff));emit('cells',row=k,context=present,values=v,deltas=results[k])
 save('summary.json',results);print(results)
elif mode in ['reference','check','export']:
 import time,numpy as np,torch
 from PIL import Image
 from main import get_args_parser
 from models import build_model,backbone
 from datasets.coco import make_coco_transforms
 torch.manual_seed(42);torch.set_num_threads(4)
 args=get_args_parser().parse_args(['--device','cpu'])
 args.aux_loss=mode!='reference'
 backbone.is_main_process=lambda:False
 model,_,post=build_model(args)
 assert hashlib.sha256(P['weights'].read_bytes()).hexdigest()=='e632da11ec76ae67bac2f8579fbed3724e08dead7d200ca13e019b197784eadc'
 with torch.serialization.safe_globals([__import__('argparse').Namespace]):
  state=torch.load(P['weights'],map_location='cpu',weights_only=True)
 model.load_state_dict(state['model'],strict=True);model.eval()
 prep=make_coco_transforms('val')
 rows=json.loads(P['list'].read_bytes())
 emit('config',args=vars(args),torch=torch.__version__,threads=4)
 with torch.inference_mode():
  for j in (sorted(int(k) for k in P if k.isdigit()) if mode=='export' else range(8)):
   r=rows[j];file=P['images']/r['file_name'] if 'images' in P else P[str(j)]
   im=Image.open(file).convert('RGB')
   assert im.size==(r['width'],r['height'])
   x,_=prep(im,None)
   t=time.monotonic();res=model([x]);elapsed=time.monotonic()-t
   a=torch.stack([torch.cat([v['pred_logits'][0],v['pred_boxes'][0]],1) for v in res.get('aux_outputs',[])+[res]])
   assert a.isfinite().all() and a.shape==((1 if mode=='reference' else 6),100,96)
   name=f'{j:03}.npy'
   with (out/name).open('xb') as fp:np.save(fp,a.numpy(),allow_pickle=False)
   delta=None
   if mode=='check':
    ref=torch.from_numpy(np.load(P['ref']/name)[-1]);delta=(ref-a[-1]).abs().max().item()
    rb=post['bbox']({'pred_boxes':ref[None,:,92:],'pred_logits':ref[None,:,:92]},torch.tensor([[im.height,im.width]]))[0]
    ab=post['bbox'](res,torch.tensor([[im.height,im.width]]))[0]
    emit('equivalence',step=j,max_abs=delta,post_max={k:(rb[k]-ab[k]).abs().max().item() for k in rb})
    assert delta<=1e-5 and torch.equal(rb['labels'],ab['labels']) and torch.allclose(rb['boxes'],ab['boxes'],atol=.001)
   emit('forward',step=j,image=r['id'],original=im.size,tensor=x.shape,padding=False,seconds=elapsed,file=name,max_abs=delta)
   if j%16==0:print(j,elapsed)
elif mode.startswith('replay'):
 import numpy as np
 from scipy.special import softmax,expit,logit
 from scipy.optimize import linear_sum_assignment as lsa
 from pycocotools.coco import COCO
 from pycocotools.cocoeval import COCOeval
 from collections import Counter
 import copy
 gt=COCO(str(P['ann']))
 ids=json.loads(P['split'].read_bytes())[:256]
 rng=np.random.default_rng(plan['seed'])
 cache={int(f.stem):f for k,v in P.items() if k.startswith('raw') for f in v.glob('*.npy')}
 assert sorted(cache)==list(range(256))
 op=mode[6:]
 total=Counter();pred=[];details=[];nseen=0
 def tobox(a):return np.column_stack((a[:,:2]-a[:,2:]/2,a[:,:2]+a[:,2:]/2))
 def area(a):return (a[...,2:]-a[...,:2]).clip(min=0).prod(-1)
 def overlap(b,g):
  x=b[:,None,:];inter=(np.minimum(x[...,2:],g[:,2:])-np.maximum(x[...,:2],g[:,:2])).clip(min=0).prod(-1)
  un=area(x)+area(g)-inter
  i=inter/np.maximum(un,1e-18)
  enc=(np.maximum(x[...,2:],g[:,2:])-np.minimum(x[...,:2],g[:,:2])).prod(-1)
  return i,i-1+un/np.maximum(enc,1e-18)
 def pairs(i,cl,y,order,t=.5,agn=False):
  good=(i>=t)&(True if agn else (cl[:,None]==y))
  a,b=lsa(-((101+i)*good)[order])
  return {int(j):int(k) for j,k in zip(b,np.asarray(order)[a]) if good[k,j]}
 def diag(i,c,y,order):
  covered=set();dup=0;target=np.zeros(100);ignore=np.zeros(100,bool)
  for k in order:
   ok=np.flatnonzero((i[k]>=.5)&(y==c[k]))
   avail=[j for j in ok if j not in covered]
   if avail:
    j=max(avail,key=lambda j:i[k,j]);covered.add(j);target[k]=1
   elif len(ok):dup+=1
   elif len(crowd):
    cr=crowd[crowd[:,4]==c[k],:4]
    if len(cr) and (((np.minimum(b[k,2:],cr[:,2:])-np.maximum(b[k,:2],cr[:,:2])).clip(min=0).prod(-1)/max(area(b[k]),1e-18))>=.5).any():ignore[k]=True
  return covered,dup,target,ignore
 def addpred(idx,B,C,S,K):
  for k in K:
   x,y,x2,y2=map(float,B[k])
   pred.append(dict(image_id=idx,category_id=int(C[k]),bbox=[x,y,x2-x,y2-y],score=float(S[k])))
 def ev(dataset,pr,which):
  dt=dataset.loadRes(copy.deepcopy(pr));ev=COCOeval(dataset,dt,'bbox');ev.params.imgIds=which
  ev.evaluate();ev.accumulate();ev.summarize()
  return dict(zip('AP AP50 AP75 APS APM APL AR1 AR10 AR100 ARS ARM ARL'.split(),ev.stats.tolist()))
 def assoc(g,y):
  if not len(y):return np.zeros((100,0)),{},0.
  gc=np.c_[(g[:,:2]+g[:,2:])/2,g[:,2:]-g[:,:2]]/scale
  cost=-p[:,y]+5*np.abs(arr[-1,:,92:][:,None]-gc).sum(-1)-2*overlap(b,g)[1]
  k,j=lsa(cost);return cost,dict(zip(map(int,j),map(int,k))),float(cost[k,j].sum())
 def inc(**d):
  total.update(d);return d
 def coarse(c):return np.array([group.get(int(x),-100-int(x)) for x in c],int)
 group={k:sorted(set(t['supercategory'] for t in gt.cats.values())).index(v['supercategory']) for k,v in gt.cats.items()}
 for m,idx in enumerate(ids):
  r=gt.imgs[idx];scale=np.array([r['width'],r['height']]*2)
  anns=[a for a in gt.imgToAnns[idx] if not a.get('iscrowd') and not a.get('ignore') and a['area']>0]
  crowd=np.array([[x,y,x+w,y+h,a['category_id']] for a in gt.imgToAnns[idx] if a.get('iscrowd') for x,y,w,h in [a['bbox']]]).reshape(-1,5)
  g=np.array([a['bbox'] for a in anns],float).reshape(-1,4);g[:,2:]+=g[:,:2];g=g.clip(0,scale)
  y=np.array([a['category_id'] for a in anns],int)
  arr=np.load(cache[m]);assert np.isfinite(arr).all()
  l=int(op[-1])-1 if op.startswith('layer') else 5
  p=softmax(arr[l,:,:92],axis=1).astype(float)
  c=p[:,:91].argmax(1);s=p[:,:91].max(1);order=np.argsort(-s,kind='stable')
  b=tobox(arr[l,:,92:].astype(float))*scale;i=overlap(b,g)[0]
  row=dict(step=m,image=idx,gt=[a['id'] for a in anns])
  if op.startswith('layer') or op.startswith('nms') or op.startswith('top'):
   K=order
   if op.startswith('nms'):
    threshold=int(op[-1])/10;K=[];bb=overlap(b,b)[0]
    for k in order:
     if not any(c[k]==c[j] and bb[k,j]>threshold for j in K):K.append(int(k))
   if op.startswith('top'):K=order[:int(op[3:])]
   addpred(idx,b,c,s,K)
   hit,dup,_,ig=diag(i,c,y,K);allhit=diag(i,c,y,order)[0]
   ng=set()
   for j in range(len(g)):
    d=np.linalg.norm((g[:,:2]+g[:,2:]-g[j,:2]-g[j,2:])/2,axis=1)/np.maximum(np.linalg.norm(g[:,2:]-g[:,:2],axis=1),np.linalg.norm(g[j,2:]-g[j,:2]))
    near=np.flatnonzero((y==y[j])&(d<=1)&(np.arange(len(y))!=j))
    if len(near):ng.add(tuple(sorted((j,int(near[d[near].argmin()])))))
   double=[v for v in ng if set(v)<=allhit]
   row.update(inc(gt_count=len(y),hits=len(hit),dup=dup,ignored=int(ig.sum()),kept=len(K),near=len(ng),both=len(double),hurt=sum(not set(v)<=hit for v in double)))
   row.update(kept_slots=list(K),matches={})
   for t in [.3,.5,.75]:
    for ag in [True,False]:
     pr=pairs(i,c,y,K,t,ag);key=('any' if ag else 'same')+str(t)
     row['matches'][key]=pr;total[key]+=len(pr)
  elif op=='flow':
   layers=[]
   for a in arr:
    pp=softmax(a[:,:92],axis=1)[:,:91];cc=pp.argmax(1);oo=np.argsort(-pp.max(1),kind='stable')
    ii=overlap(tobox(a[:,92:])*scale,g)[0];layers.append((pp,cc,oo,ii,pairs(ii,cc,y,oo[:50])))
   early=set(layers[2][-1]);late=set(layers[5][-1]);lost=early-late
   row.update(inc(gt_count=len(y),both=len(early&late),lost=len(lost),new=len(late-early),neither=len(y)-len(early|late),loss_images=int(bool(lost))))
   row['paths']=[v[-1] for v in layers];row['reasons']={}
   for j in lost:
    def feasible(agn):
     sub=sorted(late|{j});return len(pairs(i[:,sub],c,y[sub],order,.5,agn))==len(sub)
    cause='rank' if feasible(False) else 'class' if feasible(True) else 'competition' if (i[:,j]>=.5).any() else 'geometry'
    total[cause]+=1;row['reasons'][j]=cause
   tp=pairs(i,c,y,order,np.nextafter(.5,1.));faded={j:[l+1 for l,(pp,cc,oo,ii,_) in enumerate(layers[:-1]) if ii[k,j]>i[k,j] and pp[k,y[j]]>s[k]] for j,k in tp.items()}
   row['earlier_better']=faded;inc(terminal=len(tp),faded=sum(bool(v) for v in faded.values()))
  elif op.startswith('cal'):
   _,_,target,ignore=diag(i,c,y,order)
   details.append((idx,b,c,s,target,~ignore))
  elif op=='coarse':
   fine=pairs(i,c,y,order);co=pairs(i,coarse(c),coarse(y),order);ag=pairs(i,c,y,order,agn=True)
   row.update(inc(gt_count=len(y),fine=len(fine),coarse=len(co),geometry=len(ag)));row.update(fine_map=fine,coarse_map=co)
  else:
   cost,match,base=assoc(g,y);row['orig']=match
   if op=='gap':
    alt=[]
    for j,k in match.items():
     f=cost.copy();f[k,j]=np.inf
     a,z=lsa(f);other=dict(zip(map(int,z),map(int,a)))
     changed=sum(match.get(j)!=k for j,k in other.items())
     alt.append((float(f[a,z].sum()-base),changed,j,other))
    if alt:
     gap,count,_,best=min(alt,key=lambda z:z[0]);details.append(gap/count)
     row.update(gap=gap,changed=count,next=best,per_gt=gap/count)
     inc(nonempty=1,ties=int(abs(gap)<1e-10))
   elif op.startswith(('random','small')):
    n=round((nseen+len(y))/10)-round(nseen/10);nseen+=len(y)
    hide=set(map(int,rng.choice(len(y),n,replace=False) if op.startswith('random') else np.argsort([a['area'] for a in anns],kind='stable')[:n]))
    keep=[j for j in range(len(y)) if j not in hide]
    other=assoc(g[keep],y[keep])[1];neg=set(match.values())-set(other.values())
    flip=[j for j in hide if j in match and match[j] in neg and 0<p[match[j],y[j]]<1]
    row.update(hidden=sorted(hide),reassigned={keep[j]:k for j,k in other.items()},flipped=flip,gradients=[[p[match[j],y[j]]-1,.1*p[match[j],y[j]]] for j in flip])
    row.update(inc(positive=len(match),removed=len(hide),reversed=len(flip),affected_images=int(bool(flip))))
   else:
    gg=g.copy();wh=g[:,2:]-g[:,:2]
    if op in ['left','right']:gg[:,[0,2]]+=wh[:,0:1]*(.05 if op=='right' else -.05)
    else:
     z=wh*(.025 if op=='grow' else -.025);gg[:,:2]-=z;gg[:,2:]+=z
    gg=gg.clip(0,scale);other=assoc(gg,y)[1]
    row.update(inc(positive=len(match),switched=sum(other[j]!=k for j,k in match.items())));row['after']=other
    for box,a in zip(gg,anns):
     x0,y0,x1,y1=box;a['bbox']=[x0,y0,x1-x0,y1-y0];a['area']=float(a['area']*area(box)/max(1e-10,area(g[anns.index(a)])))
    addpred(idx,b,c,s,order)
  emit(op,**row)
 if op.startswith('cal'):
  def data(part):
   return np.vstack([np.stack((np.full(len(s),idx),c,s,target,np.digitize(area(b),[1024,9216])),axis=1)[valid] for idx,b,c,s,target,valid in part])
  fit=data(details[:128])
  def apply(s,sz):
   if op=='calraw':return s
   if op=='calmono':return expit(logit(s)/1.5)
   v=np.zeros_like(s)
   for z in range(3):
    for j in range(10):
     a=np.minimum(9,(fit[:,2]*10).astype(int))==j
     h=a&(fit[:,4]==z)
     if op=='calsize' and h.sum()>=30:a=h
     v[(sz==z)&(np.minimum(9,(s*10).astype(int))==j)]=(fit[a,3].sum()+1)/(a.sum()+2)
   return v
  fs=apply(fit[:,2],fit[:,4]);fp=np.sort(fs[fit[:,3]==0])[::-1]
  cutoff=float(fp[64])
  for idx,b,c,s,target,valid in details[128:]:
   z=apply(s,np.digitize(area(b),[1024,9216]));addpred(idx,b,c,z,np.argsort(-z,kind='stable'))
   emit('mapped',image=idx,target=target,valid=valid,scores=z)
  test=data(details[128:]);zs=apply(test[:,2],test[:,4]);bins=np.minimum(9,(zs*10).astype(int))
  ece=sum(abs((zs[bins==j]-test[bins==j,3]).sum()) for j in range(10))/len(zs)
  win=num=0
  for j in np.where(test[:,3]==1)[0]:
   neg=zs[(test[:,3]==0)&(test[:,0]!=test[j,0])&(test[:,1]==test[j,1])]
   win+=int((neg<zs[j]).sum())+.5*int((neg==zs[j]).sum());num+=len(neg)
  tp=int(((zs>cutoff)&(test[:,3]==1)).sum());ng=sum(not a.get('iscrowd') for idx in ids[128:] for a in gt.imgToAnns[idx])
  total.update(dict(ECE=float(ece),threshold_exclusive=cutoff,FP_per_image=float(((zs>cutoff)&(test[:,3]==0)).sum()/128),TP=tp,GT=ng,recall=tp/ng,order=win/num,pairs=num))
 if pred:
  total.update(ev(gt,pred,ids[128:] if op.startswith('cal') else ids))
 if op=='gap':total.update(dict(q25=float(np.quantile(details,.25)),median=float(np.median(details))))
 save('summary.json',dict(total));print(dict(total))
