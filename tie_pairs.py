"""Post-hoc check of an exact tie. No parameter optimization."""
import base64,io,json
from pathlib import Path
from collections import defaultdict
import numpy as np
from experiment_log import active,emit,native
import signal
signal.alarm(120)
d=active()
out=d/'outputs'
args=json.loads((d/'plan.json').read_bytes())
p={k:Path(v) for k,v in args['inputs'].items()}
def get(name,tag,key='z'):
    return np.load(io.BytesIO(base64.b64decode((p[name]/(tag+'.b64')).read_bytes())))[key]
a,b=[get(name,'final') for name in ['ignore','background']]
db=json.loads((p['r48']/'subset.json').read_bytes())
ann=defaultdict(list)
for item in db['annotations']:ann[item['image_id']].append(item)
def overlap(z,gt):
    u=z[2:]
    r=np.array([t['bbox'] for t in gt],float);r[:,2:]+=r[:,:2]
    inter=(np.minimum(u[2:],r[:,2:])-np.maximum(u[:2],r[:,:2])).clip(min=0).prod(1)
    den=(u[2:]-u[:2]).prod()+np.array([0 if t['iscrowd'] else (v[2:]-v[:2]).prod()-i for t,v,i in zip(gt,r,inter)])
    return inter/np.maximum(den,1e-15)
ids=[r['id'] for r in db['images'][512:]]
flat=a.reshape(-1,6);other=b.reshape(-1,6)
assert np.array_equal(flat[:,1],other[:,1])
def info(i):
    image=ids[i//100];z=flat[i]
    gt=[t for t in ann[image] if t['category_id']==z[1] and not t['iscrowd']]
    return [int(i),image,int(i%100),float(z[0]),float(other[i,0]),max((float(v) for u in [z,other[i]] for v in overlap(u,gt)),default=None) if gt else None]
pairs=[]
for c in np.unique(flat[:,1]):
    indices=np.where(flat[:,1]==c)[0]
    order=indices[np.argsort(-flat[indices,0],kind='stable')]
    also=indices[np.argsort(-other[indices,0],kind='stable')]
    if np.array_equal(order,also):continue
    emit('changed',label=c,moved=[info(i) for i in order[order!=also]])
    for j,t in enumerate(order):
        for k in order[:j][(other[order[:j],0]<other[t,0])&(flat[order[:j],0]>flat[t,0])]:
            row=[info(k),info(t)]
            pairs.append(row);emit('pair',label=c,members=row)
assert len(pairs)==8
result=dict(inversions=len(pairs),possibleTP=sum(any(x[-1] is not None and x[-1]>=.5 for x in r) for r in pairs),absentBoth=sum(all(x[-1] is None for x in r) for r in pairs))
(out/'summary.json').open('x').write(json.dumps(result)+'\n')
print('L38',json.dumps(result))
