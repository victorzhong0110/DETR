"""Additional paired diagnostics with no new full model forward passes."""
from resolve_queries import *

def M22():
    pool=defaultdict(list);dist=[]
    for i,(r,a) in enumerate(dev()):
        box,y,area=objects(i);g=truth(r,a)[1]
        near=relation(y,g,r)[0]
        orig=events(13)[i];p=dec(layers(i)[2],r)
        h,w=next(x['tensor'][1:] for x in events(9 if i<8 else 10 if i<96 else 11 if i<176 else 12,'forward') if x['image']==r['id'])
        delta=np.array([r['width']/w,r['height']/h]*2)*2
        shift=np.array([[1,0,1,0],[-1,0,-1,0],[0,1,0,1],[0,-1,0,-1]])*delta
        rec=[]
        for target,s in orig['paths'][2].items():
            j=int(target);x=p[s,2:];vals=ious(np.r_[x[None],x+shift],box[j:j+1])[:,0]
            key=(y[j],int(near[j]),len(y)//5,int(vals[0]*5));small=area[j]<1024
            pool[key].append((i,small,vals[0]-vals[1:].mean(),np.mean(vals[1:]<.5)))
            rec.append([j,small,vals])
        emit('pixel',step=i,delta=delta,targets=rec)
    data=np.zeros((256,6))
    for v in pool.values():
        n=np.bincount([int(b) for _,b,_,_ in v],minlength=2)
        for i,s,x,t in v:
            k=int(s);data[i,[k,k+2,k+4]]+=min(n)/n[k]*np.array([1,x,t])
    b=boot(data)
    return dict(total=total(data),IoUDrop95=ci(b[:,3]/b[:,1]-b[:,2]/b[:,0]),failure95=ci(b[:,5]/b[:,1]-b[:,4]/b[:,0]))

def M23():
    data,q=budgets()
    draws=rng.multinomial(64,np.full(64,1/64),5000)
    vals=[];byClass=[];omit=[]
    for key in ['top50','topD','distinct50','distinctD']:
        e=eval_nc(data[key]);byClass.append({c:aps({c:v}).mean() for c,v in e.items()})
        vals.append(np.concatenate([weighted_ap(e,w) for w in np.array_split(draws,50)]))
        omit.append(weighted_ap(e,np.ones((64,64),int)-np.eye(64,dtype=int)))
        emit('bootstrap',arm=key,byClass=byClass[-1],leaveOne=omit[-1])
    v=np.array([1,-1,-1,1]);inter=v@np.array(vals);jack=v@np.array(omit)
    c=np.array([v@np.array([r[i] for r in byClass]) for i in byClass[0]])
    for i in range(5):
        s=slice(1000*i,1000*(i+1));dump('rep'+str(i),draws=draws[s],values=np.array(vals)[:,s])
    return dict(interval=ci(inter),nonpositive=sum(inter<=0),jack=[jack.min(),jack.max()],classes=len(c),positive=sum(c>0),withoutTop3=np.sort(c)[:-3].mean())

def M24():
    v=np.concatenate([unpack(93,'views'+str(j)) for j in range(4)])
    counts=Counter()
    for i,e in enumerate(events(132,'choice')):
        raw=v[i,e['views']].reshape(-1,6)
        z=raw[e['kept']];a,b,y=objects(i);large=set(np.flatnonzero(y>=9216))
        f,x=next((j,k) for j,k in enumerate(events(93,'view')) if k['step']==i and k['k']==e['views'][1])
        box=x['window'];inter=(np.minimum(a[:,2:],box[2:])-np.maximum(a[:,:2],box[:2])).clip(min=0).prod(1)
        partial=(inter>0)&(inter<(a[:,2:]-a[:,:2]).prod(1)-1e-6)
        ref=raw[events(129,'choice')[i]['kept']]
        m=pairs(ref,i,.75);n=pairs(z,i,.75);recs=[]
        for j in (set(m)-set(n))&large:
            idx=events(129,'choice')[i]['kept'][m[j]]
            winners=[k for k in e['kept'] if k>=100 and raw[k,1]==raw[idx,1] and raw[k,0]>=raw[idx,0] and ious(raw[k:k+1,2:],raw[idx:idx+1,2:])[0,0]>.7]
            counts['lost']+=1;counts['partial']+=int(partial[j]);counts['cropWins']+=bool(winners)
            counts['intactCropWins']+=int(not partial[j] and bool(winners))
            recs.append([j,idx,partial[j],winners,raw[idx],raw[winners]])
        emit('source',step=i,cases=recs)
    return {k:counts[k] for k in ['lost','partial','cropWins','intactCropWins']}

def rt():
    return np.concatenate([unpack(95,'val'+str(j)) for j in range(2)])

def M25():
    teacher=rt()[:,:100];student=unpack(92,'orig')
    keep=unpack(119,'keep','mask');rows=[];cost=[];strata=[]
    for i,e in enumerate(events(119,'match')):
        t,s=teacher[i],student[i,e['assignment']]
        b,y,_=objects(i)
        def success(z):return ((ious(z[:,2:],b)>=.5)&(z[:,1,None]==y)).any(1)
        a,c=success(t),success(s)
        eq=t[:,1]==s[:,1];both=(~a)&(~c)&eq
        high=(t[:,0]>=.4)&(s[:,0]>=.4)
        row=[sum(keep[i]),sum(keep[i]&eq),sum(keep[i]&both),sum(keep[i]&high&eq),sum(keep[i]&high&both)]
        rows.append(row);cost.extend(e['cost'])
        strata.extend((2*int(len(y)>=10)+((t[:,4:]-t[:,2:4]).prod(1)>=1024).astype(int)).tolist())
        emit('agreement',step=i,counts=row,correctTeacher=a,correctStudent=c)
    def fit(xs,k):
        x=xs[:,None];u=np.quantile(x,[.2,.8]);v=np.ones(2);p=np.full(2,.5)
        for j in range(60):
            f=p*np.exp(-.5*(x-u)**2/v)/np.sqrt(v);q=f/f.sum(1,keepdims=True);p=q.mean(0)
            u=(q*x).sum(0)/q.sum(0);v=np.maximum(1e-5,(q*(x-u)**2).sum(0)/q.sum(0))
            emit('em',step=j,group=k,mean=u,weight=p,variance=v)
        return q[:,u.argmin()]
    cost=np.array(cost);strata=np.array(strata)
    globalfit=fit(cost,-1);assert np.array_equal(globalfit>=.5,keep.ravel())
    local=np.empty_like(cost)
    for k in range(4):local[strata==k]=fit(cost[strata==k],k)
    comparisons=[]
    for i,(z,pr,q,mask) in enumerate(zip(teacher,globalfit.reshape(64,100),local.reshape(64,100),keep)):
        choices=[]
        for score0 in [pr,q,z[:,0]]:
            take=[]
            for c in np.unique(z[:,1]):
                ids=np.where(z[:,1]==c)[0];take.extend(ids[np.argsort(-score0[ids],kind='stable')[:sum(mask[ids])]])
            choices.append(sorted(take))
        counts=[len(assign(z[ix],i)[0]) for ix in choices];comparisons.append(counts)
        emit('refit',step=i,choices=choices,hits=counts)
    dump('refit',pooled=globalfit,grouped=local)
    return dict(keepSameBothWrongStrongStrongWrong=total(rows),globalLocalConfidence=total(comparisons))

def M26():
    freq=Counter(a['category_id'] for _,ann in database() for a in ann)
    ne=np.median([freq[c] for c in sorted({a['category_id'] for _,ann in dev() for a in ann})])
    rows=[];drop=[]
    for i,z in enumerate(rt()):
        m,n=pairs(z,i),pairs(z[:100],i)
        b,y,_=objects(i);near=relation(y,truth(*dev()[i])[1],dev()[i][0])[0]
        for j in m.keys()-n.keys():
            k=m[j];c=y[j]
            row=[i,j,k+1,int(c),int(sum(z[:k+1,1]==c)),freq[c],int(near[j]),z[k,0]]
            drop.append(row);emit('effectiveLoss',case=row)
        rows.append([len(m),len(n),len(m.keys()-n.keys()),len(n.keys()-m.keys()),sum(freq[y[j]]<=ne for j in m)])
    assert tuple(total(rows)[:2])==(397,389)
    return dict(hits=total(rows),freqMedian=ne,tail=sum(r[5]<=ne for r in drop),near=sum(r[6] for r in drop),ranks=[r[4] for r in drop])

def M27():
    v=[]
    for name,group in [('DETR',unpack(92,'orig')),('RT',rt()[:,:100])]:
        row=[];zs=[]
        for i,z in enumerate(group):
            h,d=assign(z,i);strong=[k for k in d if z[k,0]>=.5]
            k=nms(z);zs.append(z[k]);row.append([len(d),len(strong),len(h),len(assign(z[k],i)[0])])
            emit('suppression',arm=name,step=i,kept=k,strongDuplicates=strong)
        v.append(dict(duplicates_high_hits_after=total(row),raw=score(group,None),after=score(zs,None)))
    return v

def M28():
    items=[[] for _ in range(4)];counts=[]
    for i,(r,a) in enumerate(dev()):
        x=layers(i)[-1].astype(float);u=dec(x,r);v=dec(np.c_[x[:,:92]/1.5,x[:,92:]],r)
        assert np.array_equal(u[:,1:],v[:,1:])
        j=np.argsort(-u[:,0],kind='stable')[:50];k=np.argsort(-v[:,0],kind='stable')[:50]
        for group,z in zip(items,[u[j],v[j],v[k],u[k]]):group.append(z)
        counts.append(len(set(k)-set(j)));emit('changed',step=i,before=j,after=k)
    return dict(swaps=sum(counts),images=sum(n>0 for n in counts),raw_fixed_new_onlyMembership=[score(x,None) for x in items])

def M29():
    ans=[]
    for n in [139,141,142,143,144,145,146]:
        values=events(n,'targets');s=np.concatenate([x['quality'] for x in values]);t=np.concatenate([x['target'] for x in values])
        z=np.concatenate([unpack(n,'pred'+str(j)) for j in range(4,8)])
        data=prepare_ap(z)
        def part(k):return ap({c:[(i,v,u,q[k:k+1]) for i,v,u,q in rows] for c,rows in data.items()})
        obs=[ap(data),part(0),part(5),np.mean(abs(s-t))]
        assert abs(obs[0]-summary(n)['AP'])<.001
        emit('head',arm=n,metrics=obs);ans.append(obs)
    return ans

def M30():
    rec=[]
    for i,((r,a),z) in enumerate(zip(database(),raw640(),strict=True)):
        y,g,size=truth(r,a);p=softmax(z[:,:92].astype(float),1);cost,io=geo(z[:,92:].astype(float),g)
        l=solve(cost-p[:,y]);u=solve(cost-np.log(np.maximum(p[:,y],1e-20)))
        take=np.arange(len(y));x=io[l,take];t=io[u,take]
        row=[]
        for mask in [size==0,size>0]:
            row.extend([sum(mask),sum(mask&(l!=u)),sum(mask&(x<.5)&(t>=.5)),sum(mask&(x>=.5)&(t<.5))])
        emit('positive',step=i,counts=row);rec.append(row)
    z=boot(rec);return dict(all=total(rec),smallNet95=ci(z[:,2]-z[:,3]))

if __name__=='__main__':run(globals()[mode])
