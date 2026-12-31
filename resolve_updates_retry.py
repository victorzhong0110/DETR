"""Local fixed-assignment controls and evidence from original trajectories."""
from resolution_dev import *

def metric(x):
    return [ap(prepare_ap(x)),ap(prepare_ap(x,True)),sum(len(match(z,a)) for z,(r,a) in zip(x,ground(),strict=True))]

def M31():
    data={}
    for n in [162,165,97,99,100]:
        z=unpack(n,'probe');obs=metric(z)
        assert max(abs(v-summary(n)[k]) for v,k in zip(obs,['AP','APS','hits']))<.001
        data[n]=z
        emit('replay',arm=n,metrics=obs)
    ans={}
    for a,b in [(162,165),(97,99),(99,100)]:
        vals=[]
        for c,d in [(a,a),(a,b),(b,a),(b,b)]:
            # Keep each query's predicted class and score together.
            z=np.concatenate([data[c][:,:,:2],data[d][:,:,2:]],2)
            v=metric(z);vals.append(v)
            emit('combine',scores=c,boxes=d,metrics=v)
        ans[str(b)]=vals
    return ans

def missing():
    choice=plan['arm'];masks={};quota={};nseen=0
    ordered=np.random.default_rng(42).permutation(128)
    source=events(99,'hide')
    for i,e in zip(ordered,source,strict=True):
        assert int(i)==e['index']
        quota[i]=len(e['hidden'])
    assert sum(quota.values())==88
    for i in ordered:
        n=len(db[i][1]);k=round((nseen+n)*.1)-round(nseen*.1);nseen+=n
        assert k==quota[i]
        masks[i]=rng.choice(n,k,replace=False)
    if plan['seed']==42:
        assert all(sorted(masks[e['index']])==sorted(e['hidden']) for e in source)
    variables=[]
    for i,y,g,sz,p,b,cost,io in train128():
        k=solve(cost-p[:,y]);idx=np.arange(len(k))
        hidden=np.isin(idx,masks[i]);live=~hidden
        w=np.full(100,.1);t=np.full(100,91)
        t[k[live]]=y[live];w[k[live]]=1
        if choice=='ignore':w[k[hidden]]=0
        n=len(y)
        emit('fixed',step=i,assign=k,hidden=masks[i],classes=y[hidden],small=int(sum(sz[hidden]==0)))
        variables.append((np.log(p),logit(np.clip(b,1e-7,1-1e-7)),t,w/(10+.9*n),k[live],g[live],max(1,n)))
    def gradient(i,v):
        a,b,t,w,k,g,d=variables[i];p=softmax(a+v[:92],1)
        ce=((p-np.eye(92)[t])*w[:,None]).sum(0)
        def reg(h):return np.trace(geo(expit(b[k]+v[92:]+h),g)[0])/d
        eps=1e-6
        return np.r_[ce,[(reg(h)-reg(-h))/(2*eps) for h in eps*np.eye(4)]]
    v=np.zeros(96);m=np.zeros(96);u=np.zeros(96);hist=[]
    for j,ids in enumerate(ordered.reshape(32,4),1):
        x=np.mean([gradient(i,v) for i in ids],0)
        y=x*min(1,.1/(norm(x)+1e-6));m=.9*m+.1*y;u=.999*u+.001*y*y
        v=v*(1-.003*.0001)-.003*(m/(1-.9**j))/(np.sqrt(u/(1-.999**j))+1.e-8)
        hist.append([x,y,v,m,u]);emit('step',step=j,images=ids,norm=norm(x))
    dump('states',steps=hist)
    raw=np.concatenate([np.load(f) for f in sorted(folder(68).glob('output-*.npy'))]).astype(float)
    z=[]
    for (r,a),x,e in zip(ground(),raw,events(68,'frozen'),strict=True):
        assert e['image']==r['id']
        z.append(dec(np.c_[x[:,:92]+v[:92],expit(logit(np.clip(x[:,92:],1e-7,1-1e-7))+v[92:])],r))
    z=np.asarray(z);dump('final',z=z)
    orig=np.load(__import__("io").BytesIO(base64.b64decode((folder(212)/'final.b64').read_bytes())))['z']
    start=metric(orig);assert np.allclose(start,[65.89951489130473,35.88428296144927,765])
    return dict(arm=choice,seed=plan['seed'],removed=sum(quota.values()),reference=start,end=metric(z))

def M38():
    # Exact logged final-layer assignments. Only the early slot is a proxy.
    final,third=[np.concatenate([unpack(94,'cache'+str(i),k) for i in range(4)]) for k in ['z','third']]
    answer=[]
    for n in [111,158,159,160]:
        last={e['index']:e['match'] for e in events(n,'pair')}
        results=[];num=0
        for batch in events(n,'teacher'):
            ds=[];items=[];num+=len(batch['chosen'])
            for m in batch['chosen']:
                i,j,sz,better=batch['items'][m];r,a=db[i]
                t=match(third[i],a)
                if j not in t:continue
                y,g,_=truth(r,a);s=last[i][j]
                def cx(z):
                    x=z[2:]/([r['width'],r['height']]*2)
                    return np.r_[(x[:2]+x[2:])/2,x[2:]-x[:2]]
                v=cx(third[i,t[j]]);u=cx(final[i,s])
                d=np.sign(u-v)*v*(1-v)
                if norm(d)==0:continue
                ds.append(d);items.append((i,j,v,g[j]))
            if not ds:continue
            shared=total(ds)/norm(total(ds));val=[]
            for (i,j,v,g),d in zip(items,ds):
                def err(x):return abs(expit(logit(np.clip(v,1e-7,1-1e-7))+.003*x)-g).sum()
                val.append([i,j,err(d/norm(d))-err(0),err(shared)-err(0)])
            emit('teach',step=batch['step'],arm=n,chosen=num,deltas=val);results.extend(val)
        assert num==478
        answer.append([len(results),*np.mean(np.array(results)[:,2:],axis=0)])
    return answer

def M39():
    # Teacher choice under an equal number per image and area cell on the same eligible set.
    z,t=[np.concatenate([unpack(94,'cache'+str(j),k) for j in range(4)]) for k in ('z','third')]
    by=[]
    for i,(r,a) in enumerate(db[:128]):
        y,g,size=truth(r,a);u,v=match(z[i],a),match(t[i],a);groups=defaultdict(list)
        for j in sorted(u.keys()&v.keys()):
            def cx(w):
                b=w[2:]/([r['width'],r['height']]*2)
                return np.r_[(b[:2]+b[2:])/2,b[2:]-b[:2]]
            m=cx(z[i,u[j]]);n=cx(t[i,v[j]]);d=np.sign(m-n)*n*(1-n)
            if not norm(d):continue
            io=ious(corners(np.array([m,n])),corners(g[j:j+1]))[:,0]
            groups[size[j]].append((io[0]>io[1],n,g[j],d))
        row=np.zeros(5)
        for pool in groups.values():
            flags=np.array([x[0] for x in pool]);num=sum(flags)
            if num==0 or num==len(flags):continue
            a=np.array([x[1] for x in pool]);targets=np.array([x[2] for x in pool]);d=np.array([x[3] for x in pool])
            def delta(direction):
                return (abs(expit(logit(np.clip(a,1e-7,1-1e-7))+.003*direction)-targets)-abs(a-targets)).sum(1)
            indiv=delta(d/np.linalg.norm(d,axis=1)[:,None])
            def mean_step(ix):
                s=d[ix].sum(0)
                return delta(s/max(norm(s),1e-12)).sum()
            samples=[rng.choice(len(pool),num,replace=False) for _ in range(200)]
            emit('sample',step=i,subgroup=len(pool),selection=flags,draws=samples,localChange=indiv)
            row+=np.array([num,indiv[flags].sum(),indiv.mean()*num,mean_step(flags),np.mean([mean_step(ix) for ix in samples])])
        by.append(row);emit('matched',step=i,stats=row)
    vals=boot(by)
    return dict(items=total(by),images=sum(v[0]>0 for v in by),individualDifference=ci(vals[:,1]-vals[:,2]),sharedDifference=ci(vals[:,3]-vals[:,4]))

def M40():
    # Extend the alternate assignment screen to independent four-image batches on new T512.
    allz=raw640();grads=[];data=[]
    for i,((r,a),z) in enumerate(zip(db,allz)):
        y,g,_=truth(r,a);p=softmax(z[:,:92].astype(float),1)
        cost=geo(z[:,92:].astype(float),g)[0]-p[:,y];k=solve(cost);ix=np.arange(len(k));v=cost[k,ix].sum()
        def grad(k):
            t=np.full(100,91);t[k]=y;w=np.where(t==91,.1,1.)
            return np.sum((p-np.eye(92)[t])*w[:,None],0)
        original=grad(k);grads.append(original)
        if i>=512:continue
        best=None
        for j,s in enumerate(k):
            c=cost.copy();c[s,j]=np.inf;new=solve(c);gap=cost[new,ix].sum()-v
            if best is None or gap<best[0]:best=(gap,new)
        eligible=best is not None and best[0]/sum(best[1]!=k)<=.13517
        data.append(grad(best[1]) if eligible else original)
        emit('alternative',step=i,baseline=k,alternative=best,active=eligible)
    probe=np.sum(grads[512:],0);base=np.array(grads[:512]).reshape(128,4,92).sum(1)
    alt=np.array(data).reshape(128,4,92).sum(1);delta=[]
    for j,(x,y) in enumerate(zip(base,alt)):
        if j<8 or np.array_equal(x,y):continue
        d=cos(y,probe)-cos(x,probe);delta.append(d);emit('cosine',step=j,delta=d)
    dump('grad',allGrad=grads,alternate=data)
    return dict(active=len(delta),positive=sum(x>0 for x in delta),mean=np.mean(delta),interval=ci(boot(delta)/len(delta)))
if __name__=='__main__':
    db=database()
    run(missing if 'arm' in plan else globals()[mode])
