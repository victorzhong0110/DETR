"""Prospective H128 replay. Detector-only window choice and disjoint annotation diagnostic."""
from p_eval import *
from torchvision.transforms.functional import resize as resize_tensor
import math
torch.set_num_threads(4)
net=model()
rows[:]=gt.dataset['images'][:128]
assert [r['id'] for r in rows]==json.load(open(P['split']))[512:640]
groups=defaultdict(list)
timing=[]
selection=[]
oracle=[]
identities=[]
def predict(x,tag,l=0,t=0):
    a,b=x.shape[-2:]
    start=time.perf_counter_ns()
    y=net([x])
    duration=time.perf_counter_ns()-start
    z=decode(y['pred_logits'][0],y['pred_boxes'][0],torch.tensor([b,a]*2)).numpy()
    z[:,2:]=(z[:,2:]+[l,t]*2)*np.array([r['width']/viewW,r['height']/viewH]*2)
    assert np.isfinite(z).all()
    emit('view',step=i,image=r['id'],arm=tag,size=[a,b],frame=[viewH,viewW],offset=[l,t],forward_ns=duration,pred=z)
    return z,duration
def ownership(z,rect):
    l,t,rr,bb=rect
    x,y=((z[:,2:4]+z[:,4:])*.5).T
    return (x>=l)&(x<rr)&(y>=t)&(y<bb)
def merge(z,c,rect):
    u=np.concatenate([z[~ownership(z,rect)],c[ownership(c,rect)]])
    return u[np.argsort(-u[:,0],kind='stable')[:100]]
with torch.inference_mode():
    for i,r in enumerate(rows):
        x=prep(Image.open(P['images']/r['file_name']).convert('RGB'))
        h,w=x.shape[-2:]
        hh,ww=round(h*5/9),round(w*5/9)
        corners=[(l,t) for l in [0,w-ww] for t in [0,h-hh]]
        scale=np.array([r['width']/w,r['height']/h]*2)
        rects=[np.array([l,t,l+ww,t+hh])*scale for l,t in corners]
        viewH,viewW=hh,ww
        small=resize_tensor(x,[hh,ww],antialias=True)
        low,lt=predict(small,'low')
        wh=np.maximum(0,low[:,4:]-low[:,2:4])
        p=low[:,0]
        area=wh.prod(1)*ww*hh/(r['width']*r['height'])
        active=p>=.1
        benefit=active*p*(1-p)/(1+area/1024)
        owns=np.stack([ownership(low,rect) for rect in rects])
        density=owns@active.astype(int)
        utility=owns@benefit
        choice={'utility':int(np.argmax(utility)),'density':int(np.argmax(density)),'cycle':i%4}
        selection.append([choice['utility']==choice['density'],choice['utility']==choice['cycle']])
        emit('choice',step=i,image=r['id'],rects=rects,choice=choice,density=density,utility=utility,area=area,weight=benefit)
        viewH,viewW=round(math.sqrt(2)*hh),round(math.sqrt(2)*ww)
        equal,et=predict(resize_tensor(x,[viewH,viewW],antialias=True),'equal')
        viewH,viewW=h,w
        crops=[predict(x[:,t:t+hh,l:l+ww],'corner'+str(j),l,t) for j,(l,t) in enumerate(corners)]
        high=full(i,r)[-1]
        groups['low'].append(low)
        groups['equal'].append(equal)
        groups['high'].append(high)
        timing.append([lt,et,lt+crops[choice['utility']][1],2*hh*ww,
                       round(math.sqrt(2)*hh)*round(math.sqrt(2)*ww),h*w])
        for key,j in choice.items():
            z=merge(low,crops[j][0],rects[j])
            groups[key].append(z)
            emit('merge',step=i,image=r['id'],arm=key,selected=j,z=z)
        # Use GT only after the three choices and all scored arms are finalized.
        b,y,_=objects(r)
        old=set(match(low,b,y))
        rawhits={}
        finalhits={}
        for arm,j in choice.items():
            rawhits[arm]=set(match(crops[j][0],b,y))-old
            finalhits[arm]=set(match(groups[arm][-1],b,y))-old
        left=rawhits['utility']-rawhits['density']
        right=rawhits['density']-rawhits['utility']
        identities.append([int(np.count_nonzero(utility==max(utility))>1),int(np.count_nonzero(density==max(density))>1),
                           len(left),len(right),len(left&finalhits['utility']),len(right&finalhits['density']),
                           len(rawhits['utility']&rawhits['density'])])
        emit('identity',step=i,image=r['id'],old=sorted(old),new={k:sorted(v) for k,v in rawhits.items()},
             merged={k:sorted(v) for k,v in finalhits.items()},counts=identities[-1])
        visible=[set(np.flatnonzero(((b[:,:2]>=v[:2])&(b[:,2:]<=v[2:])).all(1))) for v in rects]
        j=int(np.argmax([len(v) for v in visible]))
        inside=visible[j]
        l,t=corners[j]
        l,t,rr,bb=[round(p) for p in (l*ww/w,t*hh/h,(l+ww)*ww/w,(t+hh)*hh/h)]
        viewH,viewW=hh,ww
        reduced,duration=predict(small[:,t:bb,l:rr],'diagnostic',l,t)
        v=[len(inside)]
        for z in (high,low,crops[j][0],reduced):v.extend(len(inside&set(match(z,b,y,s))) for s in (.5,.75))
        oracle.append(v)
        emit('privileged',step=i,image=r['id'],selected=j,inside=sorted(inside),values=v)
torch.set_num_threads(1)
w=draw(len(rows))
samples={}
metrics={}
for key,zs in groups.items():
    m,ev=score(zs,key,True)
    ap=bootstrap_ap(ev,w)
    small=bootstrap_ap(ev,w,1)
    assert abs(ap[0]-m['AP'])<1.e-6 and abs(small[0]-m['APS'])<1.e-6
    hits=np.stack([counts(z,r) for z,r in zip(zs,rows,strict=True)])
    v=np.column_stack([ap,small,w@hits])
    samples[key]=v
    metrics[key]=dict(official=m,total=v[0],hits=hits)
    emit('counts',arm=key,by_image=hits)
pack('resamples',**samples)
contrasts={}
for key in ['equal','density','cycle','low','high']:
    v=samples['utility']-samples[key]
    changes=np.count_nonzero(metrics['utility']['hits']-metrics[key]['hits'],axis=0)
    contrasts[key]=dict(delta=v[0],interval=ci(v[1:]),changes=changes)
for v in metrics.values():del v['hits']
a=np.array(oracle)
g=a[:,1:3]-a[:,3:5]
c=a[:,5:7]-a[:,7:9]
mechanism={}
for name,d in [('wholePixel',g),('cropPixel',c),('interaction',c-g),('highFOV',a[:,1:3]-a[:,5:7]),('lowFOV',a[:,3:5]-a[:,7:9])]:
    v=w@d
    mechanism[name]=dict(delta=v[0],interval=ci(v[1:]),changes=np.count_nonzero(d,axis=0))
pack('windows',cost=timing,agreement=selection,diagnostic=oracle)
report(dict(identity=np.sum(identities,0),metrics=metrics,utilityMinus=contrasts,agreement=np.sum(selection,axis=0),medians=np.median(timing,axis=0),
            pixels=np.sum(timing,axis=0)[3:],privileged=a.sum(0),mechanism=mechanism))
