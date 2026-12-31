"""Compare global and per-category caps at identical score, label and box order."""
from p_eval import *
freq=next(e for e in map(json.loads,P['freq'].open()) if e['phase']=='train')['counts']
assert [e['image'] for f in sorted(P['raw'].glob('events-*.jsonl')) for e in map(json.loads,f.open()) if e['phase']=='allocation']==[r['id'] for r in rows]
data=[]
zs=[]
for i,r in enumerate(rows):
    z=unpack(P['raw']/('raw'+str(i)))['z']
    assert (np.diff(z[:,0])<=0).all()
    ranks=np.array([np.count_nonzero(z[:j+1,1]==c) for j,c in enumerate(z[:,1])])
    b,y,area=objects(r)
    keep=np.flatnonzero(ranks<=100)
    zs.append(z[keep])
    base,cat,allhits=[match(v,b,y) for v in (z[:100],z[keep],z)]
    lost=set(allhits)-set(base)
    tail={j for j in lost if freq[str(y[j])]<=6061}
    recovered=lost&set(cat)
    records=[]
    for j in sorted(lost):
        k=allhits[j]
        possible=np.flatnonzero((iou(z[:,2:],b)[:,j]>=.5)&(z[:,1]==y[j]))
        k0=possible.min()
        records.append([j,y[j],freq[str(y[j])],k+1,ranks[k],k0+1,ranks[k0],int(j in recovered)])
    data.append([len(lost),len(tail),len(recovered),len(tail&recovered),sum(j[5]>100 and j[6]<=100 and j[2]<=6061 for j in records),len(allhits),len(base),len(cat)])
    emit('rank',step=i,image=r['id'],density=len(y),lost=records,kept=keep,counts=data[-1])
metrics,ev=score(zs,'per_class')
ref=json.load(open(P['raw']/'summary.json'))
assert abs(metrics['AP']-ref['metrics']['all']['AP'])<1e-6
x=np.array(data)
assert x.sum(0)[:2].tolist()==ref['counts'][2:4]
report(dict(total=x.sum(0),images=np.count_nonzero(x,axis=0),perClass=metrics))
