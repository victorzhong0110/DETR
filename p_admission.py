"""Post hoc diagnosis of center replacement. Selection and inputs frozen at P31."""
from p_eval import *
rows[:]=gt.dataset['images'][:128]
assert [r['id'] for r in rows]==json.load(open(P['split']))[512:640]
source=json.load(open(P['prior']/'summary.json'))
saved=[{} for _ in rows]
for f in sorted(P['prior'].glob('events-*.jsonl')):
    for e in map(json.loads,f.open()):
        if e['phase'] not in ('choice','view','merge'):continue
        i=e['step']
        assert rows[i]['id']==e['image']
        if e['phase']=='choice':
            saved[i]['choice']=e['choice']
            saved[i]['rects']=np.array(e['rects'])
        elif e['phase']=='merge':saved[i]['center'+e['arm']]=np.array(e['z'])
        elif e['arm']!='diagnostic':saved[i][e['arm']]=np.array(e['pred'])
def union(low,crop,rect,style):
    assert low.shape==crop.shape==(100,6)
    u=np.concatenate([low,crop])
    ok=np.ones(len(u),bool)
    if style=='interior':
        l,t,rr,b=rect
        margin=np.array([rr-l,b-t])*.05
        lower=np.array([l,t])
        upper=np.array([rr,b])
        limit=np.array([r['width'],r['height']])
        ok[len(low):]=np.all((crop[:,2:4]>=np.where(lower>.01,lower+margin,-np.inf))&
                               (crop[:,4:]<=np.where(upper<limit-.01,upper-margin,np.inf)),axis=1)
    ix=np.flatnonzero(ok)
    if style=='pool':keep=ix[np.argsort(-u[ix,0],kind='stable')[:100]]
    else:
        boxes=torch.tensor(u[ix,2:])+2048
        keep=ix[batched_nms(boxes,torch.tensor(u[ix,0]),torch.tensor(u[ix,1],dtype=torch.long),.7).numpy()[:100]]
    return u[keep],keep
groups=defaultdict(list)
ceiling=[]
for i,(r,case) in enumerate(zip(rows,saved,strict=True)):
    low=case['low']
    for key in ['equal','low','centerutility']:groups[key].append(case[key])
    views={}
    for j in range(4):
        for style in ('pool','nms','interior'):
            z,keep=union(low,case['corner'+str(j)],case['rects'][j],style)
            views[style,j]=z
            emit('union',step=i,image=r['id'],style=style,corner=j,keep=keep,pred=z)
    for key in ('utility','density','cycle'):
        for style in ('pool','nms','interior'):
            if style=='pool' and key!='utility':continue
            groups[style+key].append(views[style,case['choice'][key]])
    # This bound is on strict count only. It is not an achievable selection rule or an AP bound.
    strict=[counts(v,r)[1] for v in [low]+[views['interior',j] for j in range(4)]]
    reference=counts(case['equal'],r)[1]
    ceiling.append([max(strict),reference,max(strict)-reference])
    emit('bound',step=i,image=r['id'],strict=strict,reference=reference)
w=draw(len(rows))
metrics={}
samples={}
for key,zs in groups.items():
    met,ev=score(zs,key,True)
    if key in ('equal','low','centerutility'):
        assert abs(met['AP']-source['metrics'][key.replace('center','')]['official']['AP'])<1.e-6
    ap=bootstrap_ap(ev,w)
    assert abs(ap[0]-met['AP'])<1.e-6
    hit=np.stack([counts(z,r) for z,r in zip(zs,rows,strict=True)])
    samples[key]=np.column_stack([ap,w@hit])
    metrics[key]=dict(ap=met,total=samples[key][0],hit=hit)
    emit('hits',arm=key,hits=hit)
pack('paired',**samples)
contrasts={}
for a,b in [('poolutility','centerutility'),('nmsutility','centerutility'),('interiorutility','centerutility'),
            ('interiorutility','nmsutility'),('interiorutility','equal'),('nmsutility','equal'),
            ('interiorutility','interiordensity'),('interiorutility','interiorcycle')]:
    v=samples[a]-samples[b]
    contrasts[a+'-'+b]=dict(delta=v[0],ci=ci(v[1:]),changes=np.count_nonzero(metrics[a]['hit']-metrics[b]['hit'],0))
for v in metrics.values():del v['hit']
z=w@np.asarray(ceiling)
report(dict(metrics=metrics,contrasts=contrasts,strictBound=[z[0],ci(z[1:])]))
