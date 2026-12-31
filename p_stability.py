"""Frozen threshold transfer from E to H. Change the ordering, leave all boxes and labels intact."""
from p_eval import *
from dev_official import label
from scipy.special import softmax
split=json.load(open(P['split']))
arms=['base','geometry','confidence','paired','shift']
n=256
cal=defaultdict(list)
observations=defaultdict(list)
groups=defaultdict(list)
for phase,table,cache,ids in [('E',gt,P['early'],split[256:512]),('H',COCO(str(P['laterAnn'])),P['late'],split[512:1000])]:
    rows[:]=table.dataset['images'][256:512] if phase=='E' else table.dataset['images']
    assert [r['id'] for r in rows]==ids
    if phase=='H':
        thresholds={}
        for arm in arms:
            false=np.concatenate(cal[arm])
            thresholds[arm]=float(np.sort(false)[-129])
            assert int((false>thresholds[arm]).sum())<=128
        emit('threshold',calibration=n,budget=128,thresholds=thresholds)
    for i,r in enumerate(rows):
        a=unpack(cache/('layers'+str(i)))['a']
        assert a.shape==(6,100,96)
        p=softmax(a[4:,:,:92].astype('f8'),axis=-1)[:,:,:91]
        assert p.shape==(2,100,91)
        j=np.arange(100)
        c=p[1].argmax(1)
        s=p[1,j,c]
        b=a[4:, :,92:].astype('f8')
        boxes=np.concatenate((b[:,:,:2]-b[:,:,2:]/2,b[:,:,:2]+b[:,:,2:]/2),axis=2)*np.array([r['width'],r['height']]*2)
        ov=iou(boxes[1],boxes[0])
        def factors(k):
            return (1+ov[j,k])/2,(1+p[0,k,c])/2
        u,v=factors(j)
        m,t=factors((j+50)%100)
        for key,scorev in zip(arms,[s,s*np.sqrt(u),s*np.sqrt(v),s*np.sqrt(u*v),s*np.sqrt(m*t)],strict=True):
            target,valid=label(boxes[1],c,scorev,table.imgToAnns[r['id']])
            assert np.isfinite(scorev).all()
            false=(target==0)&valid
            if phase=='E':
                cal[key].append(scorev[false])
                counts=None
            else:
                active=scorev>thresholds[key]
                counts=[int((active&false).sum()),int((active&(target==1)).sum()),int(active.sum())]
                observations[key].append(counts)
                groups[key].append(np.column_stack((scorev,c,boxes[1])))
            emit('stability',step=i,image=r['id'],block=phase,arm=key,score=scorev,label=c,valid=valid,target=target,counts=counts)
# score and bootstrap functions close over the ground truth in p_eval.
import p_eval
p_eval.gt=table
w=draw(len(rows))
metrics={}
resamples={}
for key in arms:
    met,ev=score(groups[key],key)
    ap=bootstrap_ap(ev,w)
    assert abs(ap[0]-met['AP'])<1.e-6
    counts=w@np.array(observations[key])
    v=np.column_stack((ap,counts[:,0]/len(rows),counts[:,1:]))
    resamples[key]=v
    metrics[key]=dict(met,operating=v[0],interval=ci(v[1:]),errors=counts[0,0],calErrors=int((np.concatenate(cal[key])>thresholds[key]).sum()))
pack('resamples',**resamples)
contrasts={}
for key in arms:
    if key=='paired':continue
    v=resamples['paired']-resamples[key]
    contrasts[key]=dict(delta=v[0],interval=ci(v[1:]),events=np.count_nonzero(np.array(observations['paired'])-np.array(observations[key]),0))
report(dict(thresholds=thresholds,columns=['AP','FP/image','TP','selected'],metrics=metrics,pairedMinus=contrasts))
