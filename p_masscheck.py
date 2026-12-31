"""Paired changes at fixed query count. Preserve incidence even when totals tie."""
from screen import *
from experiment_log import native
from collections import Counter
import signal

signal.alarm(180)
torch.set_num_threads(1)
gt=COCO(str(P['subset']))
rows=gt.dataset['images'][512:640]
grids=[1,3,5,8]
pred={k:unpack(P['k'+str(k)]/'probe')['z'] for k in grids}
weight={}
for k in grids:
    events=[e for f in sorted(P['k'+str(k)].glob('events-*.jsonl')) for e in map(json.loads,f.open()) if e['phase']=='mass']
    assert len(events)==128
    weight[k]=[]
    for e in events:
        n=len(e['original'])
        w=np.array(e['weight'])
        hit=w[np.array(e['slots'],int)].sum()
        background=w.sum()-hit
        assert abs(hit-n)<1.e-4 and abs(background-.1*(100-n))<1.e-4
        weight[k].append(e['mult'])
    emit('counts',k=k,multiplicity=weight[k])
endpoints=[]
for i,r in enumerate(rows):
    ann=[a for a in gt.imgToAnns[r['id']] if not a['iscrowd'] and a['area']>0]
    y=torch.tensor([a['category_id'] for a in ann])
    b=box_convert(torch.tensor([a['bbox'] for a in ann]).float().reshape(-1,4),'xywh','xyxy')
    endpoints.append([])
    last=None
    for k in grids:
        z=torch.from_numpy(pred[k][i])
        v=box_iou(z[:,2:],b)
        ok=(v>=.5)&(z[:,1,None]==y)
        s,t=linear_sum_assignment(((101+v)*ok).numpy(),maximize=True)
        found={int(j) for x,j in zip(s,t) if ok[x,j]}
        prior=last if last is not None else found
        counts=[len(found),int(ok.any(1).sum())-len(found),len(found-prior),len(prior-found)]
        endpoints[-1].append(counts)
        emit('effect',step=i,image=r['id'],k=k,hits=sorted(found),lost=sorted(prior-found),gained=sorted(found-prior),counts=counts)
        last=found
a=np.asarray(endpoints)
s=a.sum(0)
for k,v in zip(grids,s):
    base=json.loads((P['k'+str(k)]/'summary.json').read_bytes())
    assert [base['hits'],base['dup']]==v[:2].tolist()
draw=np.random.default_rng(42).multinomial(128,np.ones(128)/128,size=2000)
diff=np.diff(a[:,:,:2],axis=1)
samples=np.einsum('ij,jkl->ikl',draw,diff)
pack('bootstrap',draw=draw,counts=a,samples=samples)
save(native(dict(grid=grids,counts=s,changedImages=np.count_nonzero(a[:,:,2:4].sum(2),axis=0),
                 capped=[sum(x<k for x in weight[k]) for k in grids],interval=np.quantile(samples,[.025,.975],axis=0))))
