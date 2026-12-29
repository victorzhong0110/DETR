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

def folder(n): return p['r'+str(n)]
def ious(x,y):
    u=x[:,None,:]
    area=lambda b:(b[...,2:]-b[...,:2]).clip(min=0).prod(-1)
    inter=(np.minimum(u[...,2:],y[...,2:])-np.maximum(u[...,:2],y[...,:2])).clip(min=0).prod(-1)
    return inter/np.maximum(area(u)+area(y)-inter,1e-16)
def prepare_ap(zs,small=False):
    """COCO bbox AP only. Sort images and categories before stable score sorting."""
    db=json.loads((folder(48)/'subset.json').read_bytes())
    cats={a['id'] for a in db['categories']};rows=db['images'][512:512+len(zs)]
    ann=defaultdict(list);prepared=defaultdict(list);limit=1024 if small else 1e10
    for a in db['annotations']:ann[a['image_id'],a['category_id']].append(a)
    for i in sorted(range(len(rows)),key=lambda j:rows[j]['id']):
        z=zs[i];image=rows[i]['id']
        for c in sorted(cats):
            g=ann[image,c];ix=np.where(z[:,1]==c)[0];d=z[ix]
            if not g and not len(d):continue
            ix=ix[np.argsort(-d[:,0],kind='stable')][:100];d=z[ix]
            g=sorted(g,key=lambda a:bool(a['iscrowd'] or a['area']>limit))
            ignore=np.array([bool(a['iscrowd'] or a['area']>limit) for a in g],bool)
            crowd=np.array([bool(a['iscrowd']) for a in g],bool)
            boxes=np.array([a['bbox'] for a in g],float).reshape(-1,4);boxes[:,2:]+=boxes[:,:2]
            x=d[:,2:].astype(float);area=(x[:,2:]-x[:,:2]).prod(-1)
            io=ious(x,boxes)
            if crowd.any():
                inter=(np.minimum(x[:,None,2:],boxes[crowd,2:])-np.maximum(x[:,None,:2],boxes[crowd,:2])).clip(min=0).prod(-1)
                io[:,crowd]=inter/np.maximum(area[:,None],1e-16)
            valid=(~ignore).sum();m=np.zeros((10,len(d)),np.int8)
            m[:,area>limit]=-1
            for t,thr in enumerate(np.linspace(.5,.95,10)):
                used=set()
                for k in np.flatnonzero((io>=thr).any(axis=1)):
                    best=-1;level=thr
                    for j in range(len(g)):
                        if j in used and not crowd[j]:continue
                        if best>=0 and not ignore[best] and ignore[j]:break
                        if io[k,j]>=level:best=j;level=io[k,j]
                    if best>=0:
                        used.add(best);m[t,k]=-1 if ignore[best] else 1
            prepared[c].append((i,valid,d[:,0],m,ix+100*i))
    return prepared
def trace(data, name, small, watch):
    pr={}
    seq={}
    states={}
    for c,group in data.items():
        n=sum(z[1] for z in group)
        order=np.argsort(-np.concatenate([z[2] for z in group]),kind='stable')
        ids=np.concatenate([z[4] for z in group])[order]
        m=np.concatenate([z[3] for z in group],axis=1)[:,order]
        for k,i in enumerate(ids):
            if int(i) in watch:states[int(i)]=m[:,k].tolist()
        if not n:continue
        for k,row in enumerate(m):
            x=row[row>=0]
            seq[c,k]=x
            tp=x.cumsum()
            press=tp/np.arange(1,len(tp)+1)
            envelope=np.maximum.accumulate(press[::-1])[::-1]
            pr[c,k]=np.r_[envelope,0][np.searchsorted(tp/n,np.linspace(0,1,101))]
        emit('tracked',arm=name,small=small,label=c,nGT=n,detections=len(ids),tp=(m==1).sum(1))
    endpoint=float(np.mean(list(pr.values()))*100)
    old=json.loads((p[name]/'summary.json').read_bytes())['APS' if small else 'AP'][-1]
    emit('endpoint',arm=name,small=small,computed=endpoint,archived=old)
    assert abs(endpoint-old)<1e-8
    return endpoint,seq,pr,states

pairs=[e for f in sorted(p['pairs'].glob('events-*.jsonl')) for e in map(json.loads,f.open()) if e['phase']=='pair']
assert len(pairs)==8
watch={z[0] for pair in pairs for z in pair['members']}
ans={}
for small in (False,True):
    left,x,u,g=trace(prepare_ap(a,small),'ignore',small,watch)
    right,y,v,h=trace(prepare_ap(b,small),'background',small,watch)
    assert x.keys()==y.keys()==u.keys()==v.keys()
    changes=[];maximum=0
    for c,k in x:
        same=np.array_equal(x[c,k],y[c,k])
        diff=float(np.max(abs(u[c,k]-v[c,k])))
        maximum=max(maximum,diff)
        if not same:
            changes.append([c,k,diff])
            emit('sequence_change',small=small,label=c,step=k,first=x[c,k],second=y[c,k],precisionA=u[c,k],precisionB=v[c,k])
    counts=[]
    for i,pair in enumerate(pairs):
        refs=[z[0] for z in pair['members']]
        emit('pair_labels',small=small,step=i,ids=refs,first=[g[q] for q in refs],second=[h[q] for q in refs])
        counts.append(any(1 in arm[q] for q in refs for arm in [g,h]))
    ans['small' if small else 'all']=dict(AP=[left,right],cells=len(x),changed=changes,maxPrecisionDiff=maximum,actualTPpairs=sum(counts))
(out/'summary.json').open('x').write(json.dumps(ans,allow_nan=False)+'\n')
print(json.dumps(ans,allow_nan=False))
