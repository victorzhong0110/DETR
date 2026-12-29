"""Independent check of retained-set assignment ties and inference provenance."""
import json,hashlib
import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.special import softmax
from pathlib import Path
from experiment_log import active,emit
out=active()/'outputs'
P={k:Path(v) for k,v in json.load(open(active()/'plan.json'))['inputs'].items()}
manifest={v['name']:v['sha256'] for v in json.load(open(P['source']))}
images=json.load(open(P['list']))
ann={row['id']:row for row in json.load(open(P['ann']))['annotations']}
rows=[json.loads(s) for f in sorted(P['flow'].glob('events*')) for s in f.read_text().splitlines()]
assert len(rows)==len(images)==len(manifest)==256
files={int(f.stem):f for k,d in P.items() if k.startswith('raw') for f in d.glob('*.npy')}
ambig=[0,0];n=0
for m,(row,im) in enumerate(zip(rows,images)):
 idx=im['id'];fn=im['file_name']
 assert row['image']==idx and hashlib.sha256((P['photos']/fn).read_bytes()).hexdigest()==manifest[fn]
 a=np.load(files[m]);assert a.shape==(6,100,96) and a.dtype==np.float32 and np.isfinite(a).all()
 g=np.array([ann[j]['bbox'] for j in row['gt']],dtype=float).reshape(-1,4);g[:,2:]+=g[:,:2];g=g.clip(0,[im['width'],im['height']]*2)
 y=np.array([ann[j]['category_id'] for j in row['gt']])
 for t,L in enumerate([2,5]):
  p=softmax(a[L,:,:92],axis=1)[:,:91];sel=np.argsort(-p.max(1),kind='stable')[:50]
  b=a[L,sel,92:];b=np.c_[b[:,:2]-b[:,2:]/2,b[:,:2]+b[:,2:]/2]*([im['width'],im['height']]*2)
  z=(np.minimum(b[:,None,2:],g[:,2:])-np.maximum(b[:,None,:2],g[:,:2])).clip(0).prod(2)
  i=z/((b[:,2:]-b[:,:2]).prod(1)[:,None]+(g[:,2:]-g[:,:2]).prod(1)-z)
  w=np.where((i>=.5)&(p[sel].argmax(1)[:,None]==y),101+i,0)
  def best(w):
   x,j=linear_sum_assignment(w,maximize=True);return w[x,j].sum(),{int(k) for l,k in zip(x,j) if w[l,k]>0}
  value,s=best(w)
  assert s==set(map(int,row['paths'][L]))
  alt=[]
  for j in sorted(s):
   if len(s)==len(g):break
   other=w.copy();other[:,j]=0
   if abs(best(other)[0]-value)<1e-10:alt.append(j)
  ambig[t]+=len(alt)
  emit('audit',step=m,layer=L+1,image=idx,hits=sorted(s),equivalent_omissions=alt)
 n+=1
result=dict(images=n,alternatives=ambig)
print(result);(out/'summary.json').open('x').write(json.dumps(result))
