from experiment_log import active,emit
import numpy as np, json,base64,zlib,io
from pathlib import Path
out=active()/'outputs';p=json.load(open(active()/'plan.json'))['inputs']
def read(k,phase):
 return [x for x in map(json.loads,open(p[k])) if x['phase']==phase]
top=read('top','tail');events=read('neighbor','paired')
def get(a):return [x for x in events if x['arm']==a]
for a in ['top25','top75','denseK','permK','distinct25','distinct75','strata50']:
 assert [x['image'] for x in get(a)]==[x['image'] for x in top]
 assert all(x['before']==y['old'] for x,y in zip(get(a),top))
assert len(top)==64
arms={a:np.array([[x['counts'][0],x['counts'][2]] for x in get(a)]) for a in ['top25','top75','denseK','permK','distinct25','distinct75','strata50']}
arms['top50']=np.array([[x['counts']['after'],x['counts']['hurt']] for x in top])
arms['distinct50']=np.array([[x['counts']['after'],x['counts']['hurt']] for x in read('distinct','tail')])
den=np.array([x['counts']['gt'] for x in top])
quota=np.array([x['k']==75 for x in read('budget','budget')]);assert quota.sum()==32
assert np.array_equal(np.where(quota[:,None],arms['top75'],arms['top25']),arms['denseK'])
rng=np.random.default_rng(42);n=10000
idx=rng.integers(0,64,size=(n,64),dtype=np.uint8)
mask=np.zeros((n,64),bool)
for j in range(n):mask[j,rng.choice(64,32,replace=False)]=True
null=arms['top25'].sum(0)+mask@(arms['top75']-arms['top25'])
v=arms['denseK'].sum(0)
result=dict(observed=v.tolist(),randomMean=null.mean(0).tolist(),randomQuantiles=np.quantile(null,[.025,.975],axis=0).tolist(),randomAtLeast=int((null[:,0]>=v[0]).sum()))
for a,b in [('denseK','top50'),('denseK','distinct50'),('distinct25','top25'),('distinct75','top75'),('distinct50','top50')]:
 diff=arms[a]-arms[b];boot=100*diff[idx,0].sum(1)/den[idx].sum(1)
 result[a+'-'+b]=dict(delta=diff.sum(0).tolist(),wins=int((diff[:,0]>0).sum()),losses=int((diff[:,0]<0).sum()),pp=100*diff[:,0].sum()/den.sum(),ci=np.quantile(boot,[.025,.975]).tolist())
 emit('contrast',a=a,b=b,differences=diff,estimate=result[a+'-'+b])
buf=io.BytesIO();np.savez_compressed(buf,draws=idx,high=mask,null=null,gt=den,**arms)
raw=base64.b64encode(buf.getvalue())
for i in range(0,len(raw),500000):(out/f'draws-{i:06}.b64').open('xb').write(raw[i:i+500000])
(out/'summary.json').open('x').write(json.dumps(result));print(result)
