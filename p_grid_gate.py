"""P35. Check a fixed block for new matched phase contrasts, then cache missing inputs only."""
from p_eval import *
from collections import Counter

rows[:] = gt.dataset['images'][128:192]
split = json.loads(P['split'].read_bytes())
assert [r['id'] for r in rows] == split[640:704]
assert len(set(split[:1000])) == 1000
def history(name,phase):
    return [e for f in sorted(P[name].glob('events-*.jsonl'))
            for e in map(json.loads,f.open()) if e['phase']==phase]
past = [e['image'] for e in history('early','baseline')]
old = [e['image'] for e in history('prior','arm') if e['arm']=='full']
assert past == split[:32] and old == split[256:320]
used = {e['sha'] for e in history('identity','identity') if e['image'] in past+old}
assert len(used)==96
source = history('cache','forward')[128:192]
assert [e['image'] for e in source]==split[640:704]
manifest = {Path(d['file']):d['sha256'] for d in map(json.loads,P['manifest'].open())}
digest = lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
for k in ('ann','split','weights'):
    assert digest(P[k])==manifest[P[k]]
licenses={d['id']:d['url'] for d in gt.dataset['licenses']}
def design(r, shape):
    height,width = shape
    b,y,area=objects(r)
    xy=np.stack(np.meshgrid((np.arange(width)+.5)/width,(np.arange(height)+.5)/height),-1).reshape(-1,1,2)
    b=b/([r['width'],r['height']]*2)
    inside=((xy>=b[:,:2])&(xy<b[:,2:])).all(-1)
    core=set()
    for j in np.argsort(inside.sum(0)):
        if inside[:,j].any() and not any(inside[h,j] for h in core):
            core.add(int(np.flatnonzero(inside[:,j])[0]))
    k=len(core)
    n=round(.3*len(xy))
    radius=np.linalg.norm((xy-(b[:,:2]+b[:,2:])/2)*[width,height],axis=2).min(1) if len(b) else np.zeros(len(xy))
    pool=np.array(sorted(set(range(len(xy)))-core))
    pool=pool[np.argsort(radius[pool],kind='stable')]
    last=sorted(core)+pool[:n-k].tolist()
    info=dict(core=sorted(core),k=k,n=n,last=last,small=int((area<1024).sum()))
    if k==0:return dict(info,status='empty')
    assert 3*k<=n
    near=pool[:k]
    medium=pool[len(pool)//5:len(pool)//5+k]
    reserve=pool[-k:]
    available=pool[3*len(pool)//5:4*len(pool)//5]
    # Form non-overlapping adjacent distance pairs first; only then randomize.
    couples=available[:2*(len(available)//2)].reshape(-1,2)
    couples=couples[np.ptp(radius[couples],axis=1)<=.10]
    local=np.random.default_rng([cfg['seed'],r['id']])
    if len(couples)<k or radius[medium].min()-radius[near].max()<1:
        return dict(info,status='unbalanced',pairs=len(couples))
    chosen=couples[local.permutation(len(couples))[:k]]
    flip=local.integers(2,size=k)
    one=chosen[np.arange(k),flip]
    two=chosen[np.arange(k),1-flip]
    blocked=set(np.concatenate([near,medium,one,two,reserve]).tolist())
    assert len(blocked)==5*k
    fixed=[int(a) for a in pool if a not in blocked][:n-3*k]
    assert len(fixed)==n-3*k
    return dict(info,status='eligible',near=near,medium=medium,one=one,two=two,reserve=reserve,
                fixed=fixed,distances={tag:radius[a] for tag,a in
                  [('near',near),('medium',medium),('one',one),('two',two),('reserve',reserve)]})

grids=[]
for i,(r,event) in enumerate(zip(rows,source,strict=True)):
    fn=P['images']/r['file_name']
    h=digest(fn)
    assert h==manifest[fn] and h not in used
    used.add(h)
    assert r['license'] in licenses
    with Image.open(fn) as im:
        assert im.size==(r['width'],r['height'])
        im.verify()
    grid=design(r,event['shape'])
    grids.append(grid)
    emit('grid',step=i,image=r['id'],license=r['license'],terms=licenses[r['license']],
         sha256=h,shape=event['shape'],**grid)
ok=[g for g in grids if g['status']=='eligible']
small=sum(g['small']>0 for g in ok)
passed=len(ok)>=40 and small>=20 and not any(g['status']=='unbalanced' for g in grids)
result=dict(status=Counter(g['status'] for g in grids),small_images=small,
            licenses=Counter(r['license'] for r in rows),matched=sum(g['k'] for g in ok),
            max_pair_gap=max((np.max(np.abs(g['distances']['one']-g['distances']['two'])) for g in ok),default=None),
            min_separation=min((g['distances']['medium'].min()-g['distances']['near'].max() for g in ok),default=None),
            passed=passed,overlap=0)
emit('gate',**result)
if passed:
    torch.set_num_threads(4)
    net=model()
    with torch.inference_mode():
        for i,(r,event) in enumerate(zip(rows,source,strict=True)):
            with Image.open(P['images']/r['file_name']) as im:
                x=prep(im.convert('RGB'))
            feat,pos=net.backbone(nested_tensor_from_tensor_list([x]))
            src,mask=feat[-1].decompose()
            m=net.input_proj(src).flatten(2).permute(2,0,1)
            p=pos[-1].flatten(2).permute(2,0,1)
            assert torch.isfinite(m).all() and torch.isfinite(p).all() and not mask.any()
            assert list(src.shape[-2:])==event['shape']
            pack('input'+str(i),m=m,p=p,mask=mask.flatten(1),shape=event['shape'])
            emit('input',step=i,image=r['id'],shape=m.shape,position=p.shape)
report(result)
