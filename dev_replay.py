"""Exploratory paired follow-up. Invoke through ledger.py only."""
from resolve_queries import *


def archived(key):
    for role in plan['sources']:
        for e in events(int(role[1:])):
            if key in e:
                yield e


def N01():
    rows=[]
    for e in archived('changed'):
        for k,ids in enumerate(e['changed']):
            for j in ids:
                rows.append([e['image'],k,j,e['k1'][j],e['k5'][j]])
                emit('transition',record=rows[-1])
    assert len(rows)==10
    return rows


def N02():
    x=np.array([e['stats'] for e in archived('stats')])
    assert x.shape==(64,3,4)
    result=[]
    for i in range(3):
        r,a,b,y=x[:,i].T
        m=np.median(r)
        groups=[y[r>m],y[r<m]]
        emit('split',step=i,median=m,groups=groups)
        means=[boot(g,f'g{i}{j}')/len(g) for j,g in enumerate(groups)]
        result.append([[len(g),sum(g),np.count_nonzero(g)] for g in groups]+[ci(means[0]-means[1])])
    return result


def N03():
    a=np.array([e['counts'] for e in archived('counts')]).reshape(4,64,5)
    assert list(a[:,:,0].sum(1))==[342,350,341,352]
    a[:,:,2]-=a[:,:,3]
    result={}
    for name,v in [('interaction',a[3]-a[2]-a[1]+a[0]),('quota',a[1]-a[0])]:
        emit('contrast',arm=name,values=v)
        result[name]=[total(v),np.count_nonzero(v,axis=0),np.quantile(boot(v,name),[.025,.975],axis=0)]
    return result


def N04():
    data=list(archived('covered'))
    arms=[98,103,108]
    assert len(data)==96
    res={}
    for n in arms:
        rows=[]
        for i,e in enumerate(x for x in data if x['arm']==n):
            p=data[i]
            assert p['arm']==98 and p['step']==i==e['step']
            both=np.array(e['covered'],bool)&np.array(p['covered'],bool)
            delta=np.array(p['hits'],int)-np.array(e['hits'],int)
            sm=objects(i)[2]<1024
            rows.append([sum(e['hits']),sum(both),sum(delta[both]),sum(delta[both&sm])])
            emit('paired',arm=n,step=i,values=rows[-1])
        res[n]=[score(unpack(n,'pred'),None),total(rows),np.quantile(boot(rows,str(n)),[.025,.975],axis=0)]
    return res


def N05():
    rows=[]
    for i,(r,_) in enumerate(dev()):
        z=dec(layers(i)[-1],r)
        b,y,_=objects(i)
        m=events(14)[i]['matches']['same0.5']
        j=np.array(list(map(int,m)),int)
        s=np.array(list(m.values()),int)
        d=b[:,2:]-b[:,:2]
        limit=[r['width'],r['height']]*2
        v=[]
        for sign in [1,-1]:
            g=b+sign*.025*np.c_[-d,d]
            if sign==1:
                keep=((g>=0)&(g<=limit)).all(1)[j]
            locked=ious(z[s,2:],g[j]).diagonal()[keep]
            io=ious(z[:,2:],np.clip(g,0,limit))
            w=[]
            for t in np.linspace(.5,.95,10):
                ok=(io>=t)&(z[:,1,None]==y)
                u,h=linear_sum_assignment(-(101+io)*ok)
                w.append([ok[u,h].sum(),sum(locked>=t)])
            v.append(w)
        emit('thresholds',step=i,counts=v)
        rows.append([len(b),sum(keep),*total(np.subtract(*v))])
    a=boot(rows)
    assert total(rows)[1]==1157
    x,y=a[:,2]/a[:,0]/10,a[:,3]/a[:,1]/10
    return [total(rows),ci(x),ci(y),ci(x/2-y)]


def N06():
    result=[]
    for role,key in zip(plan['sources'],['targets','representatives']):
        rows=[]
        for e in events(int(role[1:])):
            if key not in e: continue
            groups=defaultdict(lambda:[[],[]])
            for item in e[key]:
                if key=='targets':
                    (_,c,s,n),lost=item
                else:
                    c,_,s,n,rank=item
                    lost=int(rank>50)
                groups[c,s][n].append(lost)
            dif=[np.mean(b)-np.mean(a) for a,b in groups.values() if a and b]
            emit('matched',arm=key,step=e['step'],diff=dif)
            if dif: rows.append(np.mean(dif))
        result.append([len(rows),np.count_nonzero(rows),np.mean(rows),ci(boot(rows,key)/len(rows))])
    return result


def N07():
    views=np.concatenate([unpack(93,'views'+str(k)) for k in range(4)])
    ref=unpack(92,'orig')
    result={}
    gains={}
    for n in range(129,134):
        counts=Counter()
        gains[n]=set()
        for i,e in enumerate(events(n,'choice')):
            r,_=dev()[i]
            p=views[i,e['views']].reshape(-1,6)
            boxes=p[:,2:]+max(r['width'],r['height'])
            boxes=boxes+p[:,1,None]*(boxes.max()+np.float32(1))
            keep=nms(np.c_[p[:,:2],boxes])
            assert keep[:100]==e['kept']
            z=p[e['kept']]
            f,raw,mid,last=[set(pairs(u,i,.75)) for u in [ref[i],p,p[keep],z]]
            lost=(f-last)&set(np.flatnonzero(objects(i)[2]>=9216))
            path={j:'absent' if j not in raw else 'nms' if j not in mid else 'cap' for j in lost}
            counts.update(path.values())
            new=set(pairs(z,i))-set(pairs(p[:100],i))
            gains[n].update((i,j) for j in new)
            emit('path',arm=n,step=i,loss=path,new=sorted(new))
        result[n]=dict(counts)
    a,b=gains[131],gains[132]
    return [result,len(a-b),len(a&b),len(b-a)]


def N08():
    data,_=budgets()
    ans={}
    for t in [.5,.75]:
        rows=defaultdict(list)
        for i,(a,b) in enumerate(zip(data['top50'],data['topD'])):
            _,y,area=objects(i)
            x,z=pairs(a,i,t),pairs(b,i,t)
            dif=[int(j in z)-int(j in x) for j in range(len(y))]
            emit('size',step=i,threshold=t,diff=dif,label=y,area=area)
            for s,c,d in zip(np.digitize(area,[1024,9216]),y,dif):
                rows[s,c].append(d)
        for s in range(3):
            sets=[v for (k,c),v in rows.items() if k==s]
            ans[t,s]=[len(sets),np.mean(np.concatenate(sets)),np.mean(list(map(np.mean,sets)))]
    return ans


def N09():
    hist=[]
    cases=[]
    for i,(r,_) in enumerate(dev()):
        e=events(13)[i]
        assert e['image']==r['id']
        z=[dec(v,r) for v in layers(i)]
        b,y,_=objects(i)
        io=np.stack([ious(u[:,2:],b) for u in z])
        for j in range(len(y)):
            k=str(j)
            if all(k not in e['paths'][t] for t in [2,5]):
                hist.append(io[:,:,j].max())
            if e['reasons'].get(k)=='geometry' and k in e['paths'][2]:
                s=e['paths'][2][k]
                t=next(t for t in range(3,6) if io[t,s,j]<.5)
                ok=io[t,:,j]>=.5
                cases.append([i,j,t,ok.any(),(ok&(z[t][:,1]==y[j])).any(),k in e['paths'][t]])
                emit('case',row=cases[-1])
    assert len(hist)==358 and len(cases)==12
    dump('best',best=hist)
    return [np.histogram(hist,[0,.3,.4,.5,.6,1.01])[0],total(np.array(cases)[:,3:])]


def N10():
    # Standardize within density bins and neighbour status, retaining common mass.
    a=np.zeros((256,2,2,30,3))
    for e in archived('samples'):
        for (_,near,d,_),small,lost,_ in e['samples']:
            a[e['step'],int(small),near,d]+=[1,lost,near]
    assert a[...,1].sum()==28
    b=boot(a.reshape(256,-1)).reshape(-1,2,2,30,3)
    v=b.sum((2,3))
    raw=np.diff(v[:,:,1]/v[:,:,0]).ravel()
    near=np.diff(v[:,:,2]/v[:,:,0]).ravel()
    w=b[...,0].min(1)
    rates=b[...,1]/np.maximum(1,b[...,0])
    adj=((rates[:,1]-rates[:,0])*w).sum((1,2))/w.sum((1,2))
    dump('adjust',data=a,raw=raw,adj=adj,near=near)
    return [ci(x) for x in [raw,near,adj,raw/2-adj]]


if __name__=='__main__':
    run(globals()[mode.rstrip("R")])
