"""Nested slot lists give an exact AP path in either order, conditional on the selected list."""
from p_eval import *
# Keep image ordering and GT mapping in the shared scoring module identical.
is_h=cfg['parameters']['arm']=='H'
if is_h:
    rows[:]=gt.dataset['images']
subset=json.load(open(P['split']))[512:1000] if is_h else json.load(open(P['split']))[256:512]
assert [r['id'] for r in rows]==subset
def events(path,phase):
    for f in sorted(path.glob('events-*.jsonl')):
        for e in map(json.loads,f.open()):
            if e['phase']==phase:yield e
forward=list(events(P['cache'],'forward'))
cases=list(events(P['contrast'],'changes'))
reference=json.load(open(P['contrast']/'summary.json'))['quota']['metrics']
groups=defaultdict(list)
for i,(r,f,e) in enumerate(zip(rows,forward,cases,strict=True)):
    assert e['image']==f['image']==r['id'] and e['step']==f['step']==i
    z=unpack(P['cache']/('quota'+str(i)))
    for key in ('top','distinct'):
        k=e['budget']
        assert k in (25,75)
        n=min(k,50)
        ix=f['slots'][key+str(k)]
        assert ix[:n]==f['slots'][key+'50'][:n] and len(set(ix))==len(ix)==k
        fixed=z[key+'50']
        dyn=z[key+str(k)]
        membership=dyn.copy()
        membership[:n]=fixed[:n]
        boxes=membership.copy()
        boxes[:n,2:]=dyn[:n,2:]
        scores=membership.copy()
        scores[:n,:2]=dyn[:n,:2]
        for name,v in [('50',fixed),('D',dyn),('M',membership),('B',boxes),('S',scores)]:
            groups[key+name].append(v)
        emit('path',image=r['id'],step=i,arm=key,k=k,slots=ix,common=n,
             flipped=int((fixed[:n,1]!=dyn[:n,1]).sum()),membership=membership,boxes=boxes,scores=scores)
w=draw(len(rows))
metric={}
samples={}
for name,zs in groups.items():
    m,ev=score(zs,name)
    if name in reference:
        for k in ('AP','AP50','AP75'):assert abs(m[k]-reference[name][k])<1.e-6
    samples[name]=np.column_stack([bootstrap_ap(ev,w,0,[t]) for t in (0,5)])
    assert np.max(np.abs(samples[name][0]-[m['AP50'],m['AP75']]))<1.e-6
    metric[name]=m
pack('resamples',**samples)
ans={}
def collect(key,v):
    a=np.column_stack([v,v[:,1]-v[:,0]])
    ans[key]=dict(effect=a[0],interval=ci(a[1:]))
effects={}
for key in ('top','distinct'):
    fixed,dyn,mem,box,scoreonly=[samples[key+n] for n in ('50','D','M','B','S')]
    effects[key]=dict(total=dyn-fixed,membership=mem-fixed,boxFirst=box-mem,
                      boxLast=dyn-scoreonly,labelFirst=scoreonly-mem,labelLast=dyn-box,
                      interaction=dyn+mem-box-scoreonly)
    for tag,v in effects[key].items():collect(key+tag,v)
for tag,v in effects['distinct'].items():collect('diff'+tag,v-effects['top'][tag])
report(dict(metrics=metric,contrasts=ans,columns=['AP50','AP75','AP75 minus AP50']))
