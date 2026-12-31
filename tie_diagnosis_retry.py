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
x,y=[get(a,'states','steps') for a in ['ignore','background']]
assert np.array_equal(get('ignore','zero'),get('background','zero'))
def events(name):return list(map(json.loads,next(p[name].glob('events*')).open()))
for a,b in zip(events('ignore'),events('background'),strict=True):
    for k in ('phase','step','batch','slots','rejected','initialIoU','image'):
        assert a.get(k)==b.get(k)
gap=np.linalg.norm(x-y,axis=-1)
for j,v in enumerate(gap):emit('grad',step=j,distances=v)
a,b=[get(name,'final') for name in ['ignore','background']]
db=json.loads((p['r48']/'subset.json').read_bytes())
ann=defaultdict(list)
for item in db['annotations']:ann[item['image_id']].append(item)
rows=[];threshold=np.linspace(.5,.95,10)
def overlap(z,gt):
    u=z[2:]
    r=np.array([t['bbox'] for t in gt],float);r[:,2:]+=r[:,:2]
    inter=(np.minimum(u[2:],r[:,2:])-np.maximum(u[:2],r[:,:2])).clip(min=0).prod(1)
    den=(u[2:]-u[:2]).prod()+np.array([0 if t['iscrowd'] else (v[2:]-v[:2]).prod()-i for t,v,i in zip(gt,r,inter)])
    return inter/np.maximum(den,1e-15)
for j,(r,u,v) in enumerate(zip(db['images'][512:],a,b,strict=True)):
    hit=order=0
    for f,g in zip(u,v):
        gt=[t for t in ann[r['id']] if t['category_id']==f[1]]
        if not gt or f[1]!=g[1]:continue
        l,m=overlap(f,gt),overlap(g,gt)
        hit+=int(np.sum((l[:,None]>=threshold)!=(m[:,None]>=threshold)))
        if max(l.max(),m.max())>=.5:
            order+=int(not np.array_equal(np.argsort(-np.where(l>=.5,l,0),kind='stable'),np.argsort(-np.where(m>=.5,m,0),kind='stable')))
    row=[sum(u[:,1]!=v[:,1]),sum(u[:,0]!=v[:,0]),abs(u[:,0]-v[:,0]).max(),abs(u[:,2:]-v[:,2:]).max(),hit,order]
    rows.append(row);emit('differences',step=j,stats=row)
flat=a.reshape(-1,6);other=b.reshape(-1,6);rank=[]
for c in np.unique(flat[:,1]):
    ix=np.where((flat[:,1]==c)&(other[:,1]==c))[0]
    s=ix[np.argsort(-flat[ix,0],kind='stable')]
    t=ix[np.argsort(-other[ix,0],kind='stable')]
    count=0
    for i,w in enumerate(s):
        count+=int(np.sum((other[s[:i],0]<other[w,0])&(flat[s[:i],0]>flat[w,0])))
    emit('rank',label=c,common=len(s),changed=int(sum(s!=t)),inversions=count)
    rank.append([int(sum(s!=t)),count])
v=np.array(rows)
result=dict(gradientSteps=int(sum(gap[:,0]>0)),endDistance=gap[-1,2],changed=v[:,[0,1,4,5]].sum(0),maximum=v[:,2:4].max(0),rank=np.sum(rank,0))
(out/'summary.json').open('x').write(json.dumps(native(result),allow_nan=False)+'\n')
print('L37',json.dumps(native(result)))
