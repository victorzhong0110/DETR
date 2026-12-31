"""Paired development metrics. COCO ignores, category caps and 101 recall points."""
from screen import *
from experiment_log import native
from collections import defaultdict
from contextlib import redirect_stdout
import signal
signal.alarm(cfg.get('seconds',1200))
torch.set_num_threads(1)
rng=np.random.default_rng(cfg['seed'])
gt=COCO(str(P['ann']))
rows=gt.dataset['images'] if cfg['protocol'] in ('P19','P24') else gt.dataset['images'][256:512]
def objects(r):
    ann=[a for a in gt.imgToAnns[r['id']] if not a['iscrowd'] and a['area']>0]
    y=np.array([a['category_id'] for a in ann],int)
    b=np.array([a['bbox'] for a in ann],float).reshape(-1,4)
    b[:,2:]+=b[:,:2]
    return b,y,np.array([a['area'] for a in ann])
def iou(b,g):
    x=np.maximum(0,np.minimum(b[:,None,2:],g[:,2:])-np.maximum(b[:,None,:2],g[:,:2])).prod(2)
    return x/np.maximum(1.e-12,(b[:,2:]-b[:,:2]).prod(1)[:,None]+(g[:,2:]-g[:,:2]).prod(1)-x)
def match(z,b,y,t=.5,n=None):
    v=iou(z[:,2:],b)
    idx=np.argsort(-z[:,0],kind='stable')[:n]
    ok=(v>=t)&(z[:,1,None]==y)
    a,j=linear_sum_assignment(-((101+v)*ok)[idx])
    return {int(h):int(k) for h,k in zip(j,idx[a]) if ok[k,h]}
def counts(z,r):
    b,y,area=objects(r)
    hit=match(z,b,y)
    strict=match(z,b,y,.75)
    return np.array([len(hit),len(strict),sum(area[j]<1024 for j in hit),
                     sum(area[j]<1024 for j in strict),sum(1024<=area[j]<9216 for j in strict),sum(area[j]>=9216 for j in strict)])
def ci(x):return np.quantile(x,[.025,.975],axis=0)
def draw(n,key='draw'):
    w=rng.multinomial(n,np.ones(n)/n,2000).astype('i2')
    pack(key,w=w)
    return np.vstack([np.ones(n,dtype='i2'),w])
def score(zs,tag,area=False):
    ids=[r['id'] for r in rows[:len(zs)]]
    records=[]
    for i,(idx,z) in enumerate(zip(ids,zs,strict=True)):
        assert np.isfinite(z).all()
        for s,c,x,y,x1,y1 in z.astype(float):
            records.append(dict(image_id=idx,category_id=int(c),bbox=[x,y,x1-x,y1-y],score=s))
    with redirect_stdout(io.StringIO()):
        ev=COCOeval(gt,gt.loadRes(records),'bbox')
        ev.params.imgIds=ids
        if not area:
            ev.params.areaRng=ev.params.areaRng[:1]
            ev.params.areaRngLbl=['all']
        ev.evaluate()
        ev.accumulate()
    raw=ev.eval['precision'][:,:,:,:,-1]
    def ap(x):
        a=x[x>=0]
        return a.mean()*100 if len(a) else None
    m=dict(AP=ap(raw[:,:,:,0]),AP50=ap(raw[0,:,:,0]),AP75=ap(raw[5,:,:,0]))
    if area:m.update(APS=ap(raw[:,:,:,1]),APS75=ap(raw[5,:,:,1]),APM75=ap(raw[5,:,:,2]),APL75=ap(raw[5,:,:,3]))
    emit('official',arm=tag,metrics=m)
    return m,ev
def bootstrap_ap(ev,w,area=0,indices=tuple(range(10))):
    """COCO precision envelopes at TP ranks, with shared image multiplicities."""
    ids={r['id']:j for j,r in enumerate(rows[:w.shape[1]])}
    result=np.zeros(len(w))
    den=np.zeros(len(w))
    groups=defaultdict(list)
    for d in ev.evalImgs:
        if d and d['aRng']==ev.params.areaRng[area]:groups[d['category_id']].append(d)
    for cat,items in groups.items():
        labels=np.zeros(len(ids))
        for d in items:labels[ids[d['image_id']]]=(d['gtIgnore']==0).sum()
        if not labels.sum():continue
        counts=w@labels
        den+=counts>0
        ix=np.argsort(-np.concatenate([d['dtScores'] for d in items]),kind='stable')
        partner=np.concatenate([np.full(len(d['dtIds']),ids[d['image_id']],int) for d in items])[ix]
        valid=np.concatenate([~d['dtIgnore'] for d in items],1)[:,ix]
        hit=np.concatenate([d['dtMatches']>0 for d in items],1)[:,ix]&valid
        for h in indices:
            j=np.flatnonzero(hit[h])
            if not len(j):continue
            for start in range(0,len(w),200):
                chunk=slice(start,start+200)
                weights=w[chunk][:,partner[:j[-1]+1]]
                rank=np.cumsum(weights*valid[h,:j[-1]+1],1,dtype='i4')[:,j]
                tp=np.cumsum(weights[:,j],1,dtype='i4')
                pr=np.maximum.accumulate((tp/np.maximum(rank,1))[:,::-1],1)[:,::-1]
                bins=np.searchsorted(np.linspace(0,1,101),tp/np.maximum(counts[chunk,None],1),side='right')
                result[chunk]+=(np.diff(bins,axis=1,prepend=0)*pr).sum(1)/(101*len(indices))
    return 100*result/den
def full(i,r):
    a=torch.tensor(unpack(P['cache']/('layers'+str(i)))['a'])
    return np.stack([decode(x[:,:92],x[:,92:],torch.tensor([r['width'],r['height']]*2)).numpy() for x in a])
def report(d):
    save(native(d))
