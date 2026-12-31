from experiment_log import active,emit
from pathlib import Path
import json,io,zlib,base64,numpy as np
out=active()/'outputs';p={k:Path(v) for k,v in json.load(open(active()/'plan.json'))['inputs'].items()}
d=np.load(io.BytesIO(base64.b64decode(b''.join(f.read_bytes() for f in sorted(p['pool'].glob('draws-*.b64'))))))
quota=np.array([x['k']==75 for f in p['quota'].glob('events*.jsonl') for x in map(json.loads,f.open()) if x['phase']=='budget'])
obs=np.where(quota[:,None],d['distinct75'],d['distinct25'])
assert obs[:,0].sum()==json.load(open(p['result']))['hits']
null=d['distinct25'].sum(0)+d['high']@(d['distinct75']-d['distinct25'])
diff=obs-d['distinct50'];inter=diff-d['denseK']+d['top50']
def ci(x):
 i=d['draws'];return np.quantile(100*x[i,0].sum(1)/d['gt'][i].sum(1),[.025,.975]).tolist()
for j in range(64):emit('paired',step=j,more=quota[j],effect=diff[j],interaction=inter[j])
res=dict(observed=obs.sum(0).tolist(),delta=diff.sum(0).tolist(),ci=ci(diff),interaction=inter.sum(0).tolist(),interactionCI=ci(inter),wins=int(sum(diff[:,0]>0)),losses=int(sum(diff[:,0]<0)),randomAtLeast=int(sum(null[:,0]>=obs[:,0].sum())),null95=np.quantile(null,[.025,.975],axis=0).tolist())
(out/'null.b64').open('xb').write(base64.b64encode(zlib.compress(null.astype('<i8').tobytes())))
(out/'summary.json').open('x').write(json.dumps(res));print(res)
