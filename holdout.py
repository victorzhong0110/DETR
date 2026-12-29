from scoring import P,loadarrays,emit,metric,label,out,save,cfg,mode
from pycocotools.coco import COCO
from pycocotools.cocoeval import COCOeval
from scipy.special import expit,logit
import json,numpy as np,hashlib
from pathlib import Path
from collections import Counter
ids=json.load(open(P['split']))[1000:]
assert len(set(ids))==4000
choice=json.load(open(P['choice']));cut=choice['threshold']
if mode=='base':
 manifest=json.load(open(P['manifest']))
 assert len(manifest)==4000
 for k,v in P.items():
  if not k.startswith('cache'):continue
  for f in v.glob('events-*.jsonl'):
   for row in map(json.loads,f.read_text().splitlines()):
    assert row['image']==ids[row['step']]
 for i,x in enumerate(manifest):
  assert x['name']==f'{ids[i]:012}.jpg' and hashlib.sha256((P['photos']/x['name']).read_bytes()).hexdigest()==x['sha256']
raw=dict(loadarrays('output'))
assert sorted(raw)==list(range(4000))
gt=COCO(str(P['ann']));pred=[];scores=[];targets=[];mask=[];objs=0
for j,idx in enumerate(ids):
 a=raw[j];s=a[:,0].astype(float);c=a[:,1].astype(int);b=a[:,2:].astype(float)
 t,v=label(b,c,s,gt.imgToAnns[idx])
 scores.append(s);targets.append(t);mask.append(v);objs+=sum(not q.get('iscrowd') for q in gt.imgToAnns[idx])
s=np.stack(scores);v=np.stack(mask);t=np.stack(targets)
def bins(sc):
 bi=np.minimum((sc*10).astype(int),9)
 return np.stack([np.bincount(bi[j],weights=(sc[j]-t[j])*v[j],minlength=10) for j in range(len(sc))])
def readout(sc,threshold):
 res=metric(sc,t,v)
 keep=(sc>threshold)&v
 res.update(TP=int(t[keep].sum()),FP=int((1-t[keep]).sum()),GT=objs,threshold=float(threshold),recall=float(t[keep].sum()/objs),fp_per_image=float((1-t[keep]).sum()/4000))
 return res
ref=readout(s,cut)
if mode=='base':score=s;thr=cut
else:
 w=json.load(open(P['params']));assert w['arm']==choice['winner'] and w['step']==128
 w=w['weight']
 def transform(x):return expit(np.exp(w[0])*logit(x)+(w[1] if len(w)>1 else 0))
 score=transform(s);thr=transform(cut)
u=np.unique(s);inversions=int(np.sum(np.diff(transform(u))<=0)) if mode!='base' else 0
assert np.isfinite(score).all()
for j,idx in enumerate(ids):
 a=raw[j]
 for k in range(100):
  x,y,u1,v1=map(float,a[k,2:]);pred.append(dict(image_id=idx,category_id=int(a[k,1]),score=float(score[j,k]),bbox=[x,y,u1-x,v1-y]))
 emit('holdout',step=j,image=idx,valid=int(v[j].sum()),tp=int(t[j].sum()),above=int(np.sum(v[j]&(score[j]>thr))))
for j in range(0,len(ids),400):
 np.save(out/f'values-{j:04}.npy',score[j:j+400])
 if mode=='base':np.save(out/f'flags-{j:04}.npy',np.stack([t[j:j+400],v[j:j+400]],2).astype(np.uint8))
e=COCOeval(gt,gt.loadRes(pred),'bbox');e.params.imgIds=ids;e.evaluate();e.accumulate();e.summarize()
result=dict(reference=ref,observed=readout(score,thr),AP=float(e.stats[0]),APS=float(e.stats[3]),AR=float(e.stats[8]),nonincreasing=inversions,decision_changes=int(((s>cut)!=(score>thr)).sum()))
if mode!='base':
 a=bins(s);b=bins(score);n=v.sum(1);rng=np.random.default_rng(42)
 diff=[]
 for step in range(2000):
  ix=rng.integers(0,len(ids),len(ids))
  diff.append((abs(a[ix].sum(0)).sum()-abs(b[ix].sum(0)).sum())/n[ix].sum())
 np.save(out/'bootstrap.npy',np.array(diff))
 result.update(gain=ref['ece']-result['observed']['ece'],interval=np.quantile(diff,[.025,.975]).tolist())
print(result);save(result)
