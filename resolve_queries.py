"""Within-image attribution of allocation and local view effects, D64 / D32."""
from resolution_dev import *

def M15():
    third=unpack(92,'orig','third');x,y=block(47),block(53)
    v=[]
    for i,(a,b) in enumerate(zip(x,y,strict=True)):
        l,r=[events(n,'tail')[i] for n in (47,53)]
        sl,sr=np.array(l['slots']),np.array(r['slots'])
        assert sorted(pairs(a,i))==l['new'] and sorted(pairs(b,i))==r['new']
        both=np.intersect1d(sl,sr)
        keep=[np.flatnonzero(np.isin(k,both)) for k in (sl,sr)]
        stats=[]
        for p,q in [(third[i,sl],third[i,sr]),(a,b),(a[keep[0]],b[keep[1]])]:
            for ag in [False,True]:
                c,d=set(pairs(p,i,agn=ag)),set(pairs(q,i,agn=ag))
                stats.append([len(c),len(d),len(d-c),len(c-d)])
        emit('switch',step=i,common=both,hits=stats)
        v.append(stats)
    return dict(third_final_common_same_any=total(v))

def budgets():
    q=np.array([e['k'] for e in events(126,'budget')])
    assert len(q)==64 and sum(q)==3200
    data={}
    for key,n,low,high in [('top',47,115,118),('distinct',53,122,124)]:
        data[key+'50']=block(n)
        for k,s in [(25,low),(75,high)]:data[key+str(k)]=unpack(s,'pred')
        data[key+'D']=[data[key+str(k)][i] for i,k in enumerate(q)]
    return data,q

def M16():
    data,q=budgets();third=unpack(92,'orig','third');rows=[]
    for i,z in enumerate(third):
        rank=np.argsort(-z[:,0],kind='stable')
        row=[]
        for k in ['25','50','75']:
            p=z[rank[:int(k)]];redundancy=len(p)-len(nms(p))
            a,b=[len(pairs(data[arm+k][i],i)) for arm in ('top','distinct')]
            row.append([redundancy,a,b,b-a])
        emit('redundancy',step=i,stats=row);rows.append(row)
    a=np.array(rows);assert list(a[:,:,3].sum(0))==[5,-1,1]
    result=[]
    for t in range(3):
        j=np.argsort(-a[:,t,0],kind='stable');x=a[j,t,3]
        r=x[:32]-x[32:]
        result.append([a[j[31:33],t,0],x[:32].sum(),x[32:].sum(),sum(x[:32]>0),sum(x[:32]<0)])
    return dict(high_low_wins_losses=result)

def weighted_ap(e,draw):
    # Image bootstrap. Tied identical copies are grouped by detection, not reranked.
    sums=np.zeros(len(draw));active=np.zeros(len(draw))
    for n,ids,hit in e.values():
        den=draw@n;active+=den>0
        keep=np.where(hit.any(1))[0]
        if not len(keep):continue
        cum=np.cumsum(draw[:,ids],axis=1)[:,keep]
        tp=np.cumsum(draw[:,ids[keep],None]*hit[keep][None],axis=1)
        pr=np.maximum.accumulate((tp/np.maximum(1,cum[:,:,None]))[:,::-1],1)[:,::-1]
        # First rank whose recall reaches each grid value. Count thresholds crossed at each rank.
        bins=np.searchsorted(np.linspace(0,1,101),tp/np.maximum(1,den[:,None,None]),side='right')
        sums+=(np.diff(bins,axis=1,prepend=0)*pr).sum((1,2))/1010
    return 100*sums/active

def M17():
    data,q=budgets()
    draws=np.vstack([np.ones(64,int),rng.multinomial(64,np.full(64,1/64),1000)])
    results=[];scores=[];obs=[];changes=[]
    for k in ['top50','topD','distinct50','distinctD']:
        z=data[k];e=eval_nc(z)
        s=aps(e);results.append(s)
        raw=np.concatenate([weighted_ap(e,w) for w in np.array_split(draws,12)])
        assert abs(raw[0]-s.mean())<1e-8,(k,raw[0],s.mean())
        scores.append(raw);v=[]
        for i,p in enumerate(z):
            h=pairs(p,i);hit,dup=assign(p,i)
            strong=set(np.flatnonzero(p[:,0]>=.5))
            v.append([len(h),len(pairs(p,i,.75)),len(strong-set(hit)),len(strong&set(dup)),len(set(hit)&strong)])
            emit('assignment',step=i,arm=k,hits=h,counts=v[-1])
        obs.append(v)
    a=np.asarray(obs);assert list(a[:,:,0].sum(1))==[342,350,341,352]
    inter=scores[0]-scores[1]-scores[2]+scores[3]
    for i,(p,r) in enumerate(zip(data['top50'],data['topD'])):
        x,y=pairs(p,i),pairs(r,i);b,_,_=objects(i);io=ious(r[:,2:],b)
        new=[io[y[t],t] for t in y.keys()-x.keys()]
        changes.extend(new);emit('gains',step=i,ious=new,lost=sorted(x.keys()-y.keys()))
    dump('resampled',weights=draws,apnc=scores,interaction=inter)
    return dict(all_50_75=[[s.mean(),s[0],s[5]] for s in results],hit50_hit75_strongFP_dup_TP=a.sum(1),high=a[:,q==75,0].sum(1),low=a[:,q==25,0].sum(1),gainNumber=len(changes),gainBelow06=sum(x<.6 for x in changes),interaction=inter[0],interval=ci(inter[1:]))

def M18():
    arms=[unpack(92,'orig')[:32],block(64),block(54),block(62)]
    rows=[];ap=[]
    for n,group in enumerate(arms):
        rec=[];suppressed=[]
        for i,p in enumerate(group):
            b,cat,_=objects(i);r,a=dev()[i];y,g,_=truth(r,a);near=relation(y,g,r)[0]
            strong=set(np.flatnonzero(p[:,0]>=.5));h,dup=assign(p,i)
            v=set(h[j] for j in strong&set(h))
            orig=arms[0][i];old=set(t for k,t in assign(orig,i)[0].items() if orig[k,0]>=.5)
            j=np.flatnonzero(~near)
            iou=ious(p[:,2:],b)
            good=(p[:,1,None]==cat)
            rec.append([len(dup),len(set(dup)&strong),len(v),len(old-v),len(v-old),len(j),sum((iou[:,j]*good[:,j]).max(0)>=.5)])
            emit('attention',step=i,arm=n,stats=rec[-1])
            suppressed.append(p[nms(p)])
        rows.append(total(rec))
        ap.append([score(group,None),score(suppressed,None)])
    return dict(dup_highDup_highTP_lostHigh_addedHigh_isolated_hit=rows,raw_afterNms=ap)

def M19():
    result=[]
    for n in [98,103,108]:
        z=unpack(n,'pred');rows=[]
        for i,(e,p) in enumerate(zip(events(n,'intervene'),z,strict=True)):
            r,a=dev()[i];b,y,areas=objects(i)
            h,w=next(q['tensor'][1:] for q in events(9 if i<8 else 10,'forward') if q['image']==r['id'])
            h,w=(h+31)//32,(w+31)//32
            grid=np.stack(np.meshgrid((np.arange(w)+.5)/w,(np.arange(h)+.5)/h),axis=-1).reshape(-1,1,2)*[r['width'],r['height']]
            inside=((grid>=b[:,:2])&(grid<b[:,2:])).all(-1)
            loc=inside[e['indices']].any(0);can=inside.any(0);hit=np.isin(np.arange(len(b)),list(pairs(p,i)))
            assert list(e['coverage'][0])==[int(loc.sum()),len(b)]
            sm=areas<1024
            row=[[sum(t),sum(t&can),sum(t&loc),sum(t&hit),sum(t&hit&loc),sum(t&hit&~loc)] for t in [sm,~sm]]
            rows.append(row);emit('grid',step=i,arm=n,stats=row,covered=loc,hits=hit)
        result.append(total(rows))
    return dict(small_other_total_possible_selected_hit_with_without=result)

def M20():
    views=np.concatenate([unpack(93,'views'+str(k)) for k in range(4)])
    byArm={};ref=unpack(92,'orig')
    for n in [129,130,131,132,133]:
        rows=[];allz=[]
        for i,e in enumerate(events(n,'choice')):
            r,a=dev()[i];b,y,area=objects(i);large=set(np.flatnonzero(area>=9216))
            p=views[i,e['views']].reshape(-1,6)
            keep=nms(p);z=p[e['kept']];allz.append(z)
            assert keep[:100]==e['kept'],(i,n)
            v=[]
            for t in [.5,.75]:
                sets=[set(pairs(q,i,t)) for q in [ref[i],p[:100],p,p[keep],z]]
                f,l,raw,mid,last=sets
                v.append([len(l),len(raw),len(mid),len(last),len(last-l),len(l-last),len((l-last)&large),len((f-raw)&large),len((raw-mid)&large),len((mid-last)&large),len(f&large),len(last&large)])
            old=set(pairs(p[:100],i));new=set(pairs(z,i))-old
            strict=set(pairs(z,i,.75));_,dup=assign(z,i)
            c=[len(new-strict),sum(z[j,0]>=.5 for j in dup)]
            emit('merge',arm=n,step=i,counts=v,extras=c,selected=e['views'])
            rows.append([*v[0],*v[1],*c])
        counts=total(rows);assert counts[3]==summary(n)['hits']
        byArm[str(n)]=dict(at50=counts[:12],at75=counts[12:24],newLoose_highDup=counts[24:],apnc=score(allz,None))
    return byArm

def M21():
    from scipy.stats import spearmanr
    order=defaultdict(list)
    for e in events(173,'timing'):
        if not e['warmup']:order[e['image']].append(e)
    records=[]
    def tokens(t):
        h,w=t[-2:];return ((h+31)//32)*((w+31)//32)
    for i,(image,both) in enumerate(order.items()):
        t={e['arm']:e for e in both}
        f=next(e for e in events(9 if i<8 else 10,'forward') if e['image']==image)
        v=[e for e in events(93,'view') if e['image']==image and (e['k']==0 or e['window']==t['crop']['window'])]
        assert len(v)==2 and t['crop']['pixels']==sum(np.prod(e['shape'][-2:]) for e in v)
        vals=[tokens(e['shape']) for e in v];base=tokens(f['tensor'])
        x=[sum(a*a for a in vals)/base**2,t['crop']['ns']/t['full']['ns'],int(both[0]['arm']=='full')]
        emit('timing',step=i,full=base,parts=vals,record=x);records.append(x)
    x,y,b=np.asarray(records).T;assert len(x)==64
    return dict(ratios=np.quantile(x,[0,.5,1]),corr=[float(spearmanr(x[m],y[m]).statistic) for m in [b>=0,b==1,b==0]],duration=np.median(y))
if __name__=='__main__':run(globals()[mode])
