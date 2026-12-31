"""Separate effective negative exposures and tail probability, common strata only."""
from p_eval import *
from dev_official import label
from scipy.special import softmax

a,b=[unpack(P['source']/'rate0')[k] for k in ('probe','dev')]
scores=np.load(P['probe'])[-128:]
tau=json.load(open(P['threshold']))['threshold']
v=[]
for i,r in enumerate(rows):
    raw=unpack(P['cache']/('layers'+str(i)))['a'][-1]
    p=softmax(raw[:,:92],axis=1)[:,:91]
    s=p.max(1).astype(float)
    c=p.argmax(1)
    box=raw[:,92:]
    x=np.c_[box[:,:2]-box[:,2:]/2,box[:,:2]+box[:,2:]/2]*np.array([r['width'],r['height']]*2)
    y,valid=label(x,c,s,gt.imgToAnns[r['id']])
    v.append(np.column_stack([s,y,valid]))
    emit('slot',step=i,image=r['id'],score=s,target=y,valid=valid)
def negatives(x):return (x[:,:,1]==0)&(x[:,:,2]==1)
v=np.stack(v)
pa,pb=map(negatives,[scores,v])
for neg,z,x in [(pa,scores,a),(pb,v,b)]:
    assert np.array_equal(neg.sum(1),x[:,1])
    assert np.array_equal((neg&(z[:,:,0]>tau)).sum(1),x[:,2])
wa,wb=draw(len(a),'pa'),draw(len(b),'pb')
result={}
for detail in [0,1]:
    def stats(x,w):
        key=np.digitize(x[:,0],[4,10])
        if detail:key=key*4+x[:,3]*2+x[:,4]
        groups=np.column_stack([key==i for i in range(12 if detail else 3)])
        return w@groups,w@(x[:,1:2]*groups),w@(x[:,2:3]*groups)
    na,ea,fa=stats(a,wa)
    nb,eb,fb=stats(b,wb)
    use=(ea[0]>0)&(eb[0]>0)
    valid=((ea[:,use]>0)&(eb[:,use]>0)).all(1)
    def subset(x):return x[valid][:,use]
    def rate(n,e,f):
        return subset(e)/subset(n).sum(1,keepdims=True),subset(f)/subset(e)
    u,r=rate(na,ea,fa)
    w,t=rate(nb,eb,fb)
    m=np.stack([(w*t-u*r).sum(1),(u*(t-r)).sum(1),((w-u)*t).sum(1),(w*(t-r)).sum(1),((w-u)*r).sum(1)],1)
    assert np.allclose(m[:,0],m[:,1]+m[:,2]) and np.allclose(m[:,0],m[:,3]+m[:,4])
    pack('decomp'+str(detail),values=m,common=use,valid=valid)
    result[str(detail)]=dict(n=len(m)-1,values=m[0],interval=ci(m[1:]),common=use)
# Refit using the original number of negative predictions allowed on the resampled probe.
train=scores[:,:,0][pa]
source=np.nonzero(pa)[0]
order=np.argsort(-train,kind='stable')
edge=np.cumsum(wa[:,source[order]],1,dtype='i4')
thresholds=train[order[(edge>64).argmax(1)]]
assert thresholds[0]==tau
test=np.sort(v[:,:,0][pb])
gap=(len(test)-np.searchsorted(test,thresholds,side='right'))/len(b)-.5
pack('refit',threshold=thresholds,gap=gap)
result['refit']=dict(original=tau,reconstructed=thresholds[0],thresholdCI=ci(thresholds[1:]),gapCI=ci(gap[1:]))
report(result)
