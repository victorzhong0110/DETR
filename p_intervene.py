"""Reuse P03 FP32 prefix. Change a single component or a paired schedule."""
from p_eval import *
import torch.nn.functional as F
torch.set_num_threads(3)
net=model()
tr=net.transformer
dec=tr.decoder
q=net.query_embed.weight[:,None]
key=cfg['protocol']
n=128 if key.startswith('P08') else 64
offset=64 if key=='P23' else 0
if offset:
    rows[:]=rows[offset:offset+n]
    expected=[e['image'] for f in sorted(P['cache'].glob('events-*.jsonl')) for e in map(json.loads,f.open()) if e['phase']=='forward']
    assert expected[offset:offset+n]==[r['id'] for r in rows]
groups=defaultdict(list)
def pred(u,r):
    x=dec.norm(u)[:,0]
    return decode(net.class_embed(x),net.bbox_embed(x).sigmoid(),torch.tensor([r['width'],r['height']]*2)).numpy()
def record(name,z):
    groups[name].append(z)
    emit('arm',step=i,image=r['id'],arm=name,hits=counts(z,r))
def step(l,u):
    return l(u,mem,memory_key_padding_mask=mask,pos=p,query_pos=q)
def direction():
    h=prefix
    for j,l in enumerate(dec.layers[3:]):
        a=l.self_attn(h+q,h+q,value=h)[0]
        b=l.self_attn(h+q,h+q,value=h,attn_mask=~torch.eye(len(q),dtype=torch.bool))[0]
        norm=lambda x:x.norm(dim=-1,keepdim=True)
        assert min(float(norm(a).min()),float(norm(b).min()))>0
        emit('vector',step=i,layer=j+4,cos=F.cosine_similarity(a,b,dim=-1),orig=norm(a),same=norm(b))
        for name,v in [('direction',b*norm(a)/norm(b)),('norm',a*norm(b)/norm(a)),('both',b)]:
            hook=l.self_attn.register_forward_hook(lambda m,x,y:(v,y[1]))
            u=step(l,h)
            hook.remove()
            for nxt in dec.layers[j+4:]:u=step(nxt,u)
            record(name+str(j+4),pred(u,r))
        h=step(l,h)
    assert np.allclose(pred(h,r),base,rtol=1.e-4,atol=.002)
def masks():
    result=defaultdict(list)
    for j,l in enumerate(dec.layers[3:]):
        a=l.self_attn.in_proj_weight
        g=torch.Generator().manual_seed(cfg['seed']+j)
        h=int(torch.randint(8,(),generator=g))
        for name in ['one','spread','legacy']:
            v=a.clone()
            if name=='one':
                idx=torch.arange(256).reshape(8,32)[h]
                v.view(3,256,256)[:,idx]=0
            elif name=='spread':
                idx=torch.cat([32*b+torch.randperm(32,generator=g)[:4] for b in range(8)])
                v.view(3,256,256)[:,idx]=0
            else:
                idx=torch.randperm(a.numel(),generator=torch.Generator().manual_seed(cfg['seed']+j))[:round(.3*a.numel())]
                v.view(-1)[idx]=0
            result[name].append(v)
            emit('mask',layer=j+4,arm=name,head=h,indices=idx,total=a.numel(),removed=int((a!=v).sum()))
    return result
def damage():
    for name,weights in masked.items():
        h=prefix
        for l,a in zip(dec.layers[3:],weights):
            v=l.self_attn.in_proj_weight
            before=v.clone()
            v.copy_(a)
            h=step(l,h)
            v.copy_(before)
        record(name,pred(h,r))
def schedule(state):
    height,width=state['shape']
    b,y,_=objects(r)
    xy=np.stack(np.meshgrid((np.arange(width)+.5)/width,(np.arange(height)+.5)/height),-1).reshape(-1,1,2)
    b=b/([r['width'],r['height']]*2)
    inside=((xy>=b[:,:2])&(xy<b[:,2:])).all(-1)
    core=set()
    for j in np.argsort(inside.sum(0)):
        if inside[:,j].any() and not any(inside[k,j] for k in core):
            core.add(int(np.flatnonzero(inside[:,j])[0]))
    k=len(core)
    n=round(.3*len(p))
    assert 2*k<=n and n+2*k<=len(p)
    radius=np.linalg.norm((xy-(b[:,:2]+b[:,2:])/2)*[width,height],axis=2).min(1) if len(b) else np.zeros(len(p))
    pool=np.array(sorted(set(range(len(p)))-core))
    pool=pool[np.argsort(radius[pool],kind='stable')]
    near=pool[:k].tolist()
    fixed=pool[k:n-k].tolist()
    place=pool[-2*k:].tolist() if k else []
    last=sorted(core)+pool[:n-k].tolist()
    first=tr.encoder.layers[0](torch.from_numpy(state['m']),src_key_padding_mask=mask,pos=p)
    done={}
    for a in range(2):
        for d in range(2):
            for swap in range(2):
                seq=[]
                for j in range(4):
                    remote=[place[:k],place[k:]]
                    slots=fixed+(sorted(core) if j%2==a else remote[swap])+(near if j%2==d else remote[1-swap])
                    assert len(set(slots))==n
                    seq.append(slots)
                seq.append(last)
                name=f't{a}{d}{swap}'
                emit('schedule',step=i,arm=name,core=sorted(core),slots=seq)
                fingerprint=tuple(tuple(sorted(s)) for s in seq)
                if fingerprint not in done:
                    u=first.clone()
                    for l,slots in zip(tr.encoder.layers[1:],seq,strict=True):
                        u[slots]=l(u,src_key_padding_mask=mask,pos=p)[slots]
                    h=torch.zeros_like(q)
                    for l in dec.layers:h=l(h,u,memory_key_padding_mask=mask,pos=p,query_pos=q)
                    done[fingerprint]=pred(h,r)
                record(name,done[fingerprint])
with torch.no_grad():
    if key.startswith('P08'):masked=masks()
    for i,r in enumerate(rows[:n]):
        state=unpack(P['cache']/('state'+str(i+offset)))
        p,prefix,mem=[torch.from_numpy(state[k]) for k in ('p','u','mem')]
        mask=torch.zeros(1,len(p),dtype=torch.bool)
        base=full(i+offset,r)[-1]
        record('full',base)
        if key in ('P07','P23'):direction()
        elif key.startswith('P08'):damage()
        elif key=='P09':schedule(state)
        else:raise ValueError(key)
torch.set_num_threads(1)
w=draw(n)
metrics={}
data={}
for arm,zs in groups.items():
    pack(arm,z=np.stack(zs))
    m,ev=score(zs,arm)
    ap=bootstrap_ap(ev,w)
    assert abs(ap[0]-m['AP'])<1.e-6
    hits=w@np.stack([counts(z,r) for z,r in zip(zs,rows)])
    keep=[]
    for ref,z,r in zip(groups['full'],zs,rows):
        b,y,_=objects(r)
        old=match(ref,b,y)
        strong={j for j,k in old.items() if ref[k,0]>=.5}
        keep.append([len(strong),len(strong&set(match(z,b,y)))])
    metrics[arm]=dict(m,counts=hits[0],strong=np.sum(keep,0))
    data[arm]=np.column_stack([ap,hits[:,0],hits[:,2]])
pack('resamples',**data)
contrasts={}
def compare(name,x):
    contrasts[name]=[x[0],ci(x[1:])]
for arm,v in data.items():
    if arm!='full':compare(arm,v-data['full'])
if key in ('P07','P23'):
    for j in '456':
        if key=='P23':
            compare('interaction'+j,data['both'+j]-data['direction'+j]-data['norm'+j]+data['full'])
        compare('directionMinusNorm'+j,data['direction'+j]-data['norm'+j])
if key=='P09':
    for a in range(2):
        for s in range(2):
            compare('sync'+str(a)+str(s),data[f't{a}{a}{s}']-data[f't{a}{1-a}{s}'])
report(dict(metrics=metrics,contrasts=contrasts))
