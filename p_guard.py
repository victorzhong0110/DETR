"""Output budget of 100 class/query pairs. Every arm uses exactly the same 300-row input."""
from p_eval import *
later=cfg['parameters']['arm']=='H'
if later:rows[:]=gt.dataset['images']
ids=json.load(open(P['split']))[512:1000] if later else json.load(open(P['split']))[256:512]
assert [r['id'] for r in rows]==ids
events=[e for f in sorted(P['raw'].glob('events-*.jsonl')) for e in map(json.loads,f.open()) if e['phase']=='allocation']
train=next(e for e in map(json.loads,P['freq'].open()) if e['phase']=='train')
freq=train['counts']
assert train['cut']==6061
groups=defaultdict(list)
stat=defaultdict(list)
for i,(r,e) in enumerate(zip(rows,events,strict=True)):
    raw=unpack(P['raw']/('raw'+str(i)))
    k,z=raw['k'],raw['z']
    assert e['image']==r['id'] and e['step']==i and (np.diff(z[:,0])<=0).all()
    q=k//80
    first={}
    for j,v in enumerate(q):first.setdefault(int(v),j)
    rank=[first[int(v)] for v in q]
    dup=[j for j in range(100) if rank[j]!=j]
    bank=[j for j in range(100,300) if rank[j]==j]
    weak=[j for j in dup if z[j,0]<.5*z[rank[j],0]]
    def edit(drop):
        return sorted((set(range(100))-set(drop))|set(bank[:len(drop)]))
    m=min(len(weak),len(bank))
    arms={'base':list(range(100)), 'unique':edit(dup[::-1][:len(bank)]),
          'guard':edit(weak[::-1][:m]), 'score':edit(dup[::-1][:m])}
    b,y,_=objects(r)
    low={j for j,c in enumerate(y) if freq[str(int(c))]<=6061}
    base=set(e['base'])
    lost=set(e['full'])-base
    for arm,chosen in arms.items():
        assert len(chosen)==len(set(chosen))==100
        v=z[chosen]
        hit=set(match(v,b,y))
        if arm=='base':assert hit==base
        groups[arm].append(v)
        rec=[len(hit),len(hit&low),len(match(v,b,y,.75)),len(hit&lost),len(hit&lost&low),
             len(base-hit),len(set(q[chosen])),len(set(chosen)-set(range(100)))]
        stat[arm].append(rec)
        emit('selection',step=i,image=r['id'],arm=arm,chosen=chosen,q=q[chosen],hits=sorted(hit),
             duplicate=dup,eligible=weak,bank=bank,counts=rec)
w=draw(len(rows))
ans={}
allrows={}
for arm,zs in groups.items():
    m,ev=score(zs,arm)
    ap=bootstrap_ap(ev,w)
    assert abs(ap[0]-m['AP'])<1.e-6
    if arm=='base':
        original=json.load(open(P['raw']/'summary.json'))['metrics']['base']
        assert abs(m['AP']-original['AP'])<1.e-6
    x=np.asarray(stat[arm])
    v=np.column_stack((ap,w@x))
    allrows[arm]=v
    ans[arm]=dict(metrics=m,total=v[0],replacedImages=np.count_nonzero(x[:,-1]))
pack('resamples',**allrows)
diff={}
for a,b in [('guard','base'),('unique','base'),('guard','score'),('guard','unique')]:
    v=allrows[a]-allrows[b]
    events=np.count_nonzero(np.asarray(stat[a])-np.asarray(stat[b]),axis=0)
    diff[a+'-'+b]=dict(delta=v[0],interval=ci(v[1:]),changes=events)
report(dict(columns=['AP','hits','lowHits','strict','restored','lowRestored','lost','queries','replaced'],
            arms=ans,diff=diff))
