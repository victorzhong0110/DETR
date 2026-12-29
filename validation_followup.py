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
def train():
    z=np.concatenate([np.load(f) for n in (51,55,65,68) for f in sorted(folder(n).glob('output-*.npy'))])[128:].astype(float)
    ids=sorted([e for n in (51,55,65,68) for e in events(n,'frozen')],key=lambda e:e['step'])[128:]
    for i,((r,ann),a,e) in enumerate(zip(extra,z,ids,strict=True)):
        assert e['image']==r['id'] and e['step']==i+128
        y,g,sz=truth(r,ann)
        p=softmax(a[:,:92],1);b=a[:,92:]
        cost,io=geo(b,g)
        yield i,y,g,sz,p,b,cost,io
def L29():
    global extra
    data=json.loads((folder(48)/'subset.json').read_bytes())
    ann=defaultdict(list)
    for a in data['annotations']:
        if a['area']>0 and not a['iscrowd']:ann[a['image_id']].append(a)
    extra=[(r,ann[r['id']]) for r in data['images'][128:]]
    return dict(classes=L20(),boxes=L21())
def L20():
    cats=json.loads((folder(48)/'subset.json').read_bytes())['categories']
    freq=Counter(a['category_id'] for r,ann in extra for a in ann)
    ids=np.array(sorted([x['id'] for x in cats],key=lambda k:(freq[k],k)))
    mapping=-np.arange(1,92)
    for v in cats:mapping[v['id']]=next(x['id'] for x in cats if x['supercategory']==v['supercategory'])
    maps=np.tile(mapping,(1001,1))
    for group in np.array_split(ids,4):maps[1:,group]=rng.permuted(maps[1:,group],axis=1)
    values=[];original=[]
    for i,y,g,sz,p,b,cost,io in train():
        cls=p[:,:91].argmax(1);j,k=np.where(io>=.5)
        def hits(c):return int(c[solve(-c),np.arange(len(y))].sum())
        flags=maps[:,cls[j]]==maps[:,y[k]]
        unique,ind=np.unique(flags,axis=0,return_inverse=True)
        pool=[]
        for f in unique:
            t=np.zeros(io.shape,int);t[j,k]=f;pool.append(hits(t))
        u=np.array(pool)[ind.ravel()]
        v=[len(same(io,p,y)[0]),int(u[0]),hits((io>=.5).astype(int))]
        original.append(v);values.append(u);emit('classes',step=i,counts=v,patterns=len(unique))
    t=total(values);dump('permuted',maps=maps.astype('i2'),counts=np.asarray(values,dtype='i2'))
    return dict(observed=total(original),opportunity=sum(c>a for a,b,c in original),randomMean=np.mean(t[1:]),ci=ci(t[1:]),tail=sum(t[1:]>=t[0]))
def L21():
    rows=[]
    for i,y,g,sz,p,b,cost,io in train():
        j,k=same(io,p,y)
        a=g[j];z=b[k]
        keep=np.all((a[:,:2]-.56*a[:,2:]>=0)&(a[:,:2]+.56*a[:,2:]<=1),axis=1)
        a=a[keep];z=z[keep]
        def calc(dx,f):
            w=a.copy();w[:,0]+=dx*w[:,2];w[:,2:]*=f
            return np.diag(geo(z,w)[1])
        m=np.stack([calc(-.05,1),calc(.05,1),calc(0,1.05),calc(0,1/1.05)],1)
        row=[len(z),*(m.sum(0)),*((m>=.75).sum(0))]
        rows.append(row);emit('interior',step=i,counts=row)
    sums=total(rows);v=np.array(rows)[rng.integers(0,512,(2000,512))].sum(1)
    diff=(v[:,[1,3]]-v[:,[2,4]])/v[:,:1];dump('mean_delta',draws=diff)
    return dict(raw=sums,mean=sums[1:5]/sums[0],leftMinusRight_growMinusShrink=np.quantile(diff,[.025,.975],axis=0))
def L28():
    blocks=[]
    for i,e in enumerate(events(18,'mapped')):
        a=logits(i+128)[:,:92].astype(float);p=softmax(a,1)[:,:91];q=softmax(a/1.5,1)[:,:91]
        s=p.max(1);v=q.max(1)
        assert np.array_equal(p.argmax(1),q.argmax(1)) and np.allclose(e['scores'],s,atol=1e-6)
        blocks.append(np.c_[np.full(100,i),p.argmax(1),e['target'],s,expit(logit(s)/1.5),v][e['valid']])
    img,c,y,s,t,v=np.concatenate(blocks).T
    rows=[]
    for j in range(128):
        d=np.zeros(6,int)
        for i in np.where((img==j)&(y==1))[0]:
            mask=(img!=j)&(c==c[i])&(y==0)
            for k,z in enumerate([t,v]):
                d[k*3:k*3+3]+=[sum(mask),sum(mask&(z>z[i])&(s<s[i])),sum(mask&(z<z[i])&(s>s[i]))]
        emit('inversion',step=j,counts=d);rows.append(d)
    return dict(counts=total(rows),classChanged=0)
def L30():
    a,b=[unpack(n,'history','steps').astype(float) for n in [144,147]]
    rows=[]
    for j,(x,y) in enumerate(zip(a,b)):
        def clip(z):return z*min(1,.1/(norm(z)+1e-6))
        assert norm(clip(x[0])-x[1])<1.e-6
        d=[norm(x[0]),norm(clip(2*x[0])-x[1])/norm(x[1]),norm(y[1]-x[1])/norm(x[1]),norm(y[2]-x[2])]
        emit('scale',step=j,stats=d);rows.append(d)
    m=np.array(rows)
    return dict(first=m[0],clipBoth=sum(m[:,0]>.1),neither=sum(m[:,0]<.05),equiv=sum(m[:,1]<.001),actual=sum(m[:,2]<.001))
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
def L31():
    answer={}
    for tag in ['5','32']:
        arms=[96,136];p=[prepare_ap(unpack(n,'probe'+tag)[:32]) for n in arms]
        obs=np.array([ap(x) for x in p]);error=np.abs(obs-([summary(n)[tag]['AP'] for n in arms] if tag=='5' else [summary(180)[k]['AP'][-1] for k in ['c5','drop']]))
        emit('validate',checkpoint=tag,ap=obs,error=error)
        assert max(error)<.001,error
        d=[]
        for i in range(32):
            pair=[ap(x,i) for x in p];emit('omit',checkpoint=tag,step=i,values=pair);d.append(pair[1]-pair[0])
        answer[tag]=dict(ap=obs,error=error,limits=[min(d),max(d)],positive=sum(v>0 for v in d))
    return answer
def fixed():
    data=[];masks=[];order=rng.permutation(128).reshape(32,4)
    for i,y,g,sz,p,b,cost,io in train128():
        k=solve(cost-p[:,y]);ids=np.arange(len(k));bad=io[k,ids]<.3
        sameSize=np.zeros(len(k),bool)
        for c in range(3):
            q=ids[sz==c];sameSize[rng.choice(q,int(bad[q].sum()),replace=False)]=True
        remove={'L32':np.zeros(len(k),bool),'L36':sameSize}.get(mode,bad)
        live=~remove;w=np.full(100,.1);t=np.full(100,91)
        t[k[live]]=y[live];w[k[live]]=1
        if mode in ['L33','L36']:w[k[remove]]=0
        n=int(live.sum()) if mode=='L35' else len(y)
        masks.append([sum(bad),sum(bad&sameSize),sum(remove)])
        emit('fixed',step=i,slots=k,rejected=ids[remove],initialIoU=io[k,ids])
        data.append((np.log(p),logit(np.clip(b,1.e-7,1-1.e-7)),t,w/(10+.9*n),k[live],g[live],max(n,1)))
    def grad(i,v):
        a,b,t,w,k,g,d=data[i];p=softmax(a+v[:92],1)
        cc=((p-np.eye(92)[t])*w[:,None]).sum(0)
        def box(h):return np.trace(geo(expit(b[k]+v[92:]+h),g)[0])/d
        eps=1e-6
        return np.r_[cc,[(box(h)-box(-h))/(2*eps) for h in eps*np.eye(4)]]
    v=np.zeros(96);mu=np.zeros_like(v);nu=np.zeros_like(v);history=[]
    for j,ix in enumerate(order,1):
        x=np.mean([grad(i,v) for i in ix],axis=0)
        clipped=x*min(1,.1/(norm(x)+1.e-6))
        mu=.9*mu+.1*clipped;nu=.999*nu+.001*clipped**2
        v=v*(1-.003*.0001)-.003*(mu/(1-.9**j))/(np.sqrt(nu/(1-.999**j))+1.e-8)
        assert np.isfinite(v).all()
        history.append([x,clipped,v,mu,nu])
        emit('fixed_step',step=j,batch=ix,norm=norm(x))
    raw=np.concatenate([np.load(f) for f in sorted(folder(68).glob('output-*.npy'))]).astype(float)
    def predict(state):
        z=[]
        for (r,_),a,e in zip(ground(),raw,sorted(events(68,'frozen'),key=lambda e:e['step']),strict=True):
            assert r['id']==e['image']
            p=softmax(a[:,:92]+state[:92],1)[:,:91];b=expit(logit(np.clip(a[:,92:],1e-7,1-1e-7))+state[92:])
            z.append(np.c_[p.max(1),p.argmax(1),np.c_[b[:,:2]-b[:,2:]/2,b[:,:2]+b[:,2:]/2]*np.array([r['width'],r['height']]*2)])
        return np.stack(z)
    a=predict(np.zeros(96));z=predict(v)
    dump('states',steps=history)
    dump('zero',z=a)
    dump('final',z=z)
    hits=compare([a,z])
    return dict(hit=hits,masks=total(masks),AP=[ap(prepare_ap(x)) for x in [a,z]],APS=[ap(prepare_ap(x,True)) for x in [a,z]])
import signal
signal.alarm(120)
emit('begin',protocol=mode,sources=plan['sources'])
result=fixed() if mode in ['L32','L33','L34','L35','L36'] else globals()[mode]()
(out/'summary.json').open('x').write(json.dumps(native(result),allow_nan=False)+'\n')
emit('done',protocol=mode)
print(mode,json.dumps(native(result),allow_nan=False))
