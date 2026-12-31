"""Local fixed-assignment controls and evidence from original trajectories."""
from resolution_dev import *

def metric(x):
    return [ap(prepare_ap(x)),ap(prepare_ap(x,True)),sum(len(match(z,a)) for z,(r,a) in zip(x,ground(),strict=True))]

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
        if choice=='soft':
            live=np.ones(len(y),bool)
            t[k]=y
            w[k]=1-len(masks[i])/max(1,len(y))
        elif choice=='ignore':w[k[hidden]]=0
        n=len(y)
        emit('fixed',step=i,assign=k,hidden=masks[i],classes=y[hidden],small=int(sum(sz[hidden]==0)))
        variables.append((np.log(p),logit(np.clip(b,1e-7,1-1e-7)),t,w/(10+.9*n),k[live],g[live],max(1,n)))
    def gradient(i,v):
        a,b,t,w,k,g,d=variables[i];p=softmax(a+v[:92],1)
        ce=((p-np.eye(92)[t])*w[:,None]).sum(0)
        def reg(h):return np.trace(geo(expit(b[k]+v[92:]+h),g)[0])/d * (w[k[0]]*(10+.9*d) if choice=="soft" and len(k) else 1)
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


if __name__=="__main__":
    db=database()
    run(missing)
