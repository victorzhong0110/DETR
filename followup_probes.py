"""Paired replays of sealed outputs. Each protocol is a separate ledger invocation."""
import sys,json,io,base64,zlib
from pathlib import Path
from collections import Counter,defaultdict
from decimal import Decimal
from functools import lru_cache
import numpy as np
from scipy.special import softmax,logit,expit
from scipy.optimize import linear_sum_assignment,brentq
from experiment_log import active,emit,native

root=active()
plan=json.loads((root/'plan.json').read_bytes())
mode=sys.argv[1]
assert mode==plan['protocol']
out=root/'outputs'
rng=np.random.default_rng(plan['seed'])
def folder(n): return Path(plan['inputs']['r'+str(n)])
def summary(n): return json.loads((folder(n)/'summary.json').read_bytes())
@lru_cache(None)
def events(n,phase=None):
    return [e for p in sorted(folder(n).glob('events-*.jsonl')) for e in map(json.loads,p.open()) if not phase or e['phase']==phase]
def unpack(n,name,key='z'):
    raw=b''.join(f.read_bytes() for f in sorted(folder(n).glob(name+'.*.b64')))
    return np.load(io.BytesIO(zlib.decompress(base64.b64decode(raw))))[key]
def dump(name,**data):
    buf=io.BytesIO()
    np.savez_compressed(buf,**data)
    (out/(name+'.b64')).open('xb').write(base64.b64encode(buf.getvalue()))
def total(x): return np.sum(x,axis=0)
def norm(x): return np.linalg.norm(x)
def cos(x,y):
    t=norm(x)*norm(y)
    return np.dot(x,y)/t if t else None
def ci(v): return np.quantile(v,[.025,.975])
def paired(*rows):
    for r in zip(*rows,strict=True):
        assert len({e['image'] for e in r})==1
        yield r
def ious(x,y):
    u=x[:,None,:]
    area=lambda b:(b[...,2:]-b[...,:2]).clip(min=0).prod(-1)
    inter=(np.minimum(u[...,2:],y[...,2:])-np.maximum(u[...,:2],y[...,:2])).clip(min=0).prod(-1)
    return inter/np.maximum(area(u)+area(y)-inter,1e-16)
def L40():
    results=Counter()
    for i,(x,a,b,*tail) in enumerate(paired(events(13),events(34),events(14),events(35),events(36))):
        early=x['paths'][2]
        late=x['paths'][5]
        ranks={}
        for j in set(late)-set(early):
            rep=a['matches']['same0.5'].get(j)
            rank=None if rep is None else a['kept_slots'].index(rep)+1
            ranks[j]=rank
            results['notMatched' if rank is None else 'outside' if rank>50 else 'inside']+=1
        follow={}
        for j,code in x['reasons'].items():
            if code!='geometry':continue
            k=early[j]
            seq=[{kind:[g for g,s in layer['matches'][kind].items() if s==k and g!=j] for kind in ('same0.5','any0.5')} for layer in [*tail,b]]
            follow[j]=dict(slot=k,neighbors=seq)
            for kind in seq[0]:
                results[kind+'at6']+=int(bool(seq[-1][kind]))
                results[kind+'ever']+=int(any(t[kind] for t in seq))
            results['geom']+=1
        if ranks or follow:emit('slots',step=i,image=x['image'],originalRanks=ranks,otherGT=follow)
    assert results['geom']==12 and results['outside']+results['inside']+results['notMatched']==47
    return dict(results)

def decoded(x):
    p=softmax(x[:,:92],axis=1)[:,:91]
    c=x[:,92:94];w=x[:,94:]
    return np.c_[p.max(1),p.argmax(1),c-w/2,c+w/2]

def blocks(n):
    return [decoded(x[-1]) for f in sorted(folder(n).glob('block-*.npy')) for x in np.load(f)]

def overlap(arms):
    r={}
    for name,zs in arms.items():
        rows=[]
        for i,z in enumerate(zs):
            z=z[np.argsort(-z[:,0],kind='stable')]
            s,c=z[:,0],z[:,1]
            hit=np.tril((ious(z[:,2:],z[:,2:])>.7)&(c[:,None]==c)&(s[:,None]<s),-1).any(1)
            row=[len(s),hit.sum(),*[(hit&(s>=t)).sum() for t in [.3,.5,.7]],hit[:10].sum(),sum(s>=.5)]
            emit('overlap',step=i,arm=name,stats=row,overlapRanks=np.flatnonzero(hit)+1)
            rows.append(row)
        r[name]=total(rows)
    return r

def L41():
    counts=[e['k'] for e in events(126,'budget')]
    assert counts==[e['quota'] for e in events(175,'selected')]
    assert len(counts)==64 and sum(counts)==3200
    arms={}
    for name,n,lo,hi in [('top',47,115,118),('distinct',53,122,124)]:
        fix=blocks(n);assert len(fix)==64
        saved={25:unpack(lo,'pred'),75:unpack(hi,'pred')}
        for s in [lo,hi]:
            assert [x['image'] for x in events(n,'tail')]==[x['image'] for x in events(s,'intervene')]
        arms[name+'50']=fix
        arms[name+'Density']=[saved[k][i] for i,k in enumerate(counts)]
    return overlap(arms)

def L42():
    base=[decoded(np.load(folder(9 if j<8 else 10)/f'{j:03}.npy')[-1]) for j in range(32)]
    arms={'reference':base,'damage':blocks(64),'self':blocks(54),'zero':blocks(62)}
    assert all(len(z)==32 for z in arms.values())
    return overlap(arms)

def L43():
    tags=json.loads((folder(48)/'subset.json').read_bytes())
    size=Counter(a['image_id'] for a in tags['annotations'] if not a['iscrowd'] and a['area']>0)
    groups=np.digitize([size[r['id']] for r in tags['images']],[4,10])
    x=np.concatenate([np.load(folder(69)/f'samples-{j}.npy') for j in range(0,640,160)])
    assert [r['id'] for r in tags['images']]==[e['image'] for e in events(69,'labels')]
    neg=np.where((x[:,:,1]==0)&(x[:,:,2]==1),x[:,:,0],-1)
    threshold=summary(76)['threshold']
    assert threshold==np.sort(neg[512:].ravel())[::-1][64]
    fp=(neg>threshold).sum(1)
    profiles=[]
    for name,s in [('probe',slice(512,640)),('other',slice(0,512))]:
        w=np.bincount(groups[s],minlength=3)
        assert np.all(w)
        rate=np.bincount(groups[s],weights=fp[s],minlength=3)/w
        emit('profile',arm=name,counts=w,rates=rate,fp=fp[s],groups=groups[s])
        profiles.append((w/w.sum(),rate))
    (w,r),(v,t)=profiles
    index=rng.integers(0,128,(2000,128),dtype=np.uint8)
    pool=np.sort(neg[:512].ravel())
    thresholds=[]
    for i,ids in enumerate(index):
        a=neg[512+ids].ravel()
        thresholds.append(np.partition(a,-65)[-65])
        if i%100==99:emit('batch',first=i-99,last=i)
    rate=(len(pool)-np.searchsorted(pool,thresholds,side='right'))/512
    dump('draws',indices=index,cut=thresholds,fp=rate)
    return dict(cut=threshold,baseline=w@r,other=v@t,compositionFirst=(v-w)@r,compositionLast=(v-w)@t,cut95=ci(thresholds),other95=ci(rate))

import signal
signal.alarm(120)
emit('begin',protocol=mode,sources=plan['sources'])
result=globals()[mode]()
(out/'summary.json').open('x').write(json.dumps(native(result),allow_nan=False)+'\n')
print(mode,json.dumps(native(result)))
