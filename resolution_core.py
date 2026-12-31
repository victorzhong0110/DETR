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
def ground(train=False):
    data=json.loads((folder(48)/'subset.json').read_bytes())
    ann=defaultdict(list)
    for a in data['annotations']:
        if a['area']>0 and not a['iscrowd']: ann[a['image_id']].append(a)
    return [(r,ann[r['id']]) for r in (data['images'][:128] if train else data['images'][512:])]
def ious(x,y):
    u=x[:,None,:]
    area=lambda b:(b[...,2:]-b[...,:2]).clip(min=0).prod(-1)
    inter=(np.minimum(u[...,2:],y[...,2:])-np.maximum(u[...,:2],y[...,:2])).clip(min=0).prod(-1)
    return inter/np.maximum(area(u)+area(y)-inter,1e-16)
def match(z,ann):
    boxes=np.array([a['bbox'] for a in ann],np.float32).reshape(-1,4)
    boxes[:,2:]+=boxes[:,:2]
    io=ious(z[:,2:],boxes)
    good=(io>=.5)&(z[:,1,None]==np.array([a['category_id'] for a in ann]))
    a,b=linear_sum_assignment((101+io)*good,maximize=True)
    return {int(j):int(i) for i,j in zip(a,b) if good[i,j]}
def compare(arms,check=None):
    hits=[];sets=[]
    for i,(r,ann) in enumerate(ground()[:len(arms[0])]):
        pairs=[match(x[i],ann) for x in arms]
        emit('gt',step=i,image=r['id'],pairs=pairs)
        sets.append([set(p) for p in pairs])
        hits.append([len(p) for p in pairs])
    h=np.asarray(hits)
    if check is not None: assert np.array_equal(h.sum(0),check),(h.sum(0),check)
    return dict(hits=h.sum(0),gain=total([[len(b-a) for b in bs] for a,*bs in sets]),
                lost=total([[len(a-b) for b in bs] for a,*bs in sets]),win=(h>h[:,0:1]).sum(0),loss=(h<h[:,0:1]).sum(0))
def logits(index):
    n=9 if index<8 else 10 if index<96 else 11 if index<176 else 12
    return np.load(folder(n)/f'{index:03}.npy')[-1]
def geo(b,g):
    def corners(x): return np.c_[x[:,:2]-x[:,2:]/2,x[:,:2]+x[:,2:]/2]
    x,y=corners(b),corners(g)
    io=ious(x,y)
    enc=(np.maximum(x[:,None,2:],y[:,2:])-np.minimum(x[:,None,:2],y[:,:2])).prod(-1)
    union=(b[:,None,2:].prod(-1)+g[:,2:].prod(-1))/(1+io)
    return 5*np.abs(b[:,None]-g).sum(-1)-2*(io-1+union/np.maximum(1e-15,enc)),io
def truth(r,ann):
    y=np.array([a['category_id'] for a in ann],int)
    t=np.array([a['bbox'] for a in ann]).astype(float).reshape(-1,4)/([r['width'],r['height']]*2)
    g=np.c_[t[:,:2]+t[:,2:]/2,t[:,2:]]
    return y,g,np.array([int(a['area']>=1024)+int(a['area']>=9216) for a in ann],int)
def train128():
    z=np.concatenate([np.load(f) for n in (51,55) for f in sorted(folder(n).glob('output-*.npy'))])[:128].astype(float)
    ids=events(51,'frozen')+events(55,'frozen')
    for i,(r,ann) in enumerate(ground(True)):
        assert ids[i]['image']==r['id'] and ids[i]['step']==i
        y,g,sz=truth(r,ann)
        p=softmax(z[i,:,:92],1);b=z[i,:,92:]
        cost,io=geo(b,g)
        yield i,y,g,sz,p,b,cost,io
def solve(c): return linear_sum_assignment(c.T)[1]
def same(io,p,y):
    c=p[:,:91].argmax(1);ok=(c[:,None]==y)&(io>=.5)
    k=solve(-(101+io)*ok);j=np.flatnonzero(ok[k,np.arange(len(k))])
    return j,k[j]
def prepare_ap(zs,small=False):
    """COCO bbox AP only. Sort images and categories before stable score sorting."""
    db=json.loads((folder(48)/'subset.json').read_bytes())
    cats={a['id'] for a in db['categories']};rows=db['images'][512:512+len(zs)]
    ann=defaultdict(list);prepared=defaultdict(list);limit=1024 if small else 1e10
    for a in db['annotations']:ann[a['image_id'],a['category_id']].append(a)
    for i in sorted(range(len(rows)),key=lambda j:rows[j]['id']):
        z=zs[i];image=rows[i]['id']
        for c in sorted(cats):
            g=ann[image,c];d=z[z[:,1]==c]
            if not g and not len(d):continue
            d=d[np.argsort(-d[:,0],kind='stable')][:100]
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
            prepared[c].append((i,valid,d[:,0],m))
    return prepared
def ap(prepared,skip=-1):
    results=[]
    for group in prepared.values():
        rows=[r for r in group if r[0]!=skip];n=sum(r[1] for r in rows)
        if not n:continue
        order=np.argsort(-np.concatenate([r[2] for r in rows]),kind='stable')
        m=np.concatenate([r[3] for r in rows],axis=1)[:,order]
        tp=np.cumsum(m==1,axis=1);tot=np.cumsum(m>=0,axis=1)
        prec=np.maximum.accumulate((tp/np.maximum(tot,1))[:,::-1],axis=1)[:,::-1]
        for u,p in zip(tp,prec):
            results.append(np.r_[p,0][np.searchsorted(u/n,np.linspace(0,1,101))].mean())
    return 100*np.mean(results)

def run(fn):
    import signal
    signal.alarm(180)
    emit('start_test',protocol=mode,seed=plan['seed'],sources=plan['sources'])
    result=native(fn())
    with (out/'summary.json').open('x') as f:
        f.write(json.dumps(result,allow_nan=False)+'\n')
    print(mode,json.dumps(result,allow_nan=False))
    emit('finish_test',protocol=mode)

def database():
    db=json.loads((folder(48)/'subset.json').read_bytes())
    a=defaultdict(list)
    for x in db['annotations']:
        if not x['iscrowd'] and x['area']>0:a[x['image_id']].append(x)
    return [(r,a[r['id']]) for r in db['images']]

def raw640():
    z=np.concatenate([np.load(p) for n in [51,55,65,68] for p in sorted(folder(n).glob('output-*.npy'))])
    ids=[e['image'] for n in [51,55,65,68] for e in events(n,'frozen')]
    assert ids==[r['id'] for r,a in database()] and len(z)==640
    return z

def corners(a):
    return np.c_[a[:,:2]-a[:,2:]/2,a[:,:2]+a[:,2:]/2]
def dec(z,r):
    p=softmax(z[:,:92],1)[:,:91]
    return np.c_[p.max(1),p.argmax(1),corners(z[:,92:])*([r['width'],r['height']]*2)]

def relation(y,g,r):
    scale=np.array([r['width'],r['height']])
    lengths=np.linalg.norm(g[:,2:]*scale,axis=1)
    d=np.linalg.norm((g[:,None,:2]-g[:,:2])*scale,axis=2)/np.maximum(lengths[:,None],lengths)
    near=(d<=1)&(y[:,None]==y)&~np.eye(len(y),dtype=bool)
    pairs=set()
    for j in np.flatnonzero(near.any(1)):
        other=np.where(near[j],d[j],np.inf).argmin()
        pairs.add(tuple(sorted([int(j),int(other)])))
    return near.any(1),sorted(pairs),d

def boot(rows,name='resample',draws=2000):
    a=np.asarray(rows)
    w=rng.multinomial(len(a),np.full(len(a),1/len(a)),draws)
    delta=w@a
    # Sums with the seed and draw algorithm above. Keep the raw draws in separate parts.
    for j in range(0,len(delta),400):
        dump(name+str(j),counts=w[j:j+400].astype('i2'),sums=delta[j:j+400])
    return delta
