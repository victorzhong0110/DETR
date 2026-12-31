"""Verified ordinary COCO GTs. APnc excludes crowd annotations everywhere."""
from resolution_core import *

@lru_cache(None)
def dev():
    rows=json.loads((folder(234)/'verified.json').read_bytes())
    imgs=json.loads((folder(4)/'images.json').read_bytes())
    assert [i for i,_ in rows]==[r['id'] for r in imgs]
    return [(r,a) for r,(_,a) in zip(imgs,rows)]

def layers(i):
    return np.load(folder(9 if i<8 else 10 if i<96 else 11 if i<176 else 12)/f'{i:03}.npy')

def objects(i):
    r,a=dev()[i];b=np.array([x['bbox'] for x in a],float).reshape(-1,4);b[:,2:]+=b[:,:2]
    return b,np.array([x['category_id'] for x in a],int),np.array([x['area'] for x in a])

def pairs(z,i,t=.5,agn=False):
    b,y,_=objects(i);io=ious(z[:,2:],b)
    good=(io>=t)&(True if agn else z[:,1,None]==y)
    k,j=linear_sum_assignment(-((101+io)*good))
    return {int(v):int(u) for u,v in zip(k,j) if good[u,v]}

def nms(z):
    kept=[];cover=ious(z[:,2:],z[:,2:])
    for k in np.argsort(-z[:,0],kind='stable'):
        if not any((cover[k,kept]>.7)&(z[kept,1]==z[k,1])):kept.append(int(k))
    return kept

def assign(z,i,threshold=.5):
    b,y,_=objects(i);io=ious(z[:,2:],b)
    taken=set();hit={};dup=[]
    for k in np.argsort(-z[:,0],kind='stable'):
        ok=np.where((y==z[k,1])&(io[k]>=threshold))[0]
        av=[j for j in ok if j not in taken]
        if av:
            j=max(av,key=lambda j:io[k,j]);taken.add(j);hit[k]=j
        elif len(ok):dup.append(k)
    return hit,dup

def block(n):
    return [dec(a[-1],r) for a,(r,_) in zip(np.concatenate([np.load(f) for f in sorted(folder(n).glob('block-*.npy'))]),dev())]

def eval_nc(zs,record=None):
    # Build complete score-ordered correct/incorrect lists by class and IoU.
    labels=defaultdict(list);pred=defaultdict(list)
    for i,z in enumerate(zs):
        for j,a in enumerate(dev()[i][1]):labels[a['category_id']].append(i)
        order=np.argsort(-z[:,0],kind='stable')
        flags=np.zeros((len(z),10),bool)
        for col,thr in enumerate(np.linspace(.5,.95,10)):
            hit,_=assign(z,i,thr)
            if hit:flags[list(hit),col]=True
        if record is not None:emit('pr',step=i,arm=record,tpMasks=np.packbits(flags,axis=1))
        for j in order:pred[int(z[j,1])].append((z[j,0],dev()[i][0]['id'],i,j,flags[j]))
    results={}
    for c,ids in sorted(labels.items()):
        q=sorted(pred[c],key=lambda row:(-row[0],row[1],row[3]))
        flags=np.array([r[4] for r in q],int).reshape(-1,10)
        ids2=np.array([r[2] for r in q],int)
        results[c]=(np.bincount(ids,minlength=len(zs)),ids2,flags)
    return results

def aps(data,w=None):
    v=[]
    for n,ids,flag in data.values():
        m=len(ids)
        if w is None:w=np.ones(len(n),int)
        den=n@w
        if not den:continue
        cnt=w[ids]
        tp=np.cumsum(flag*cnt[:,None],0)
        pre=tp/np.maximum(1,np.cumsum(cnt)[:,None])
        best=np.maximum.accumulate(pre[::-1],0)[::-1]
        v.append([np.r_[b,0][np.searchsorted(t/den,np.linspace(0,1,101))].mean() for t,b in zip(tp.T,best.T)])
    return 100*np.mean(v,0)

def score(zs,tag):
    m=aps(eval_nc(zs,tag));return [m.mean(),m[0],m[5]]

def M10():
    stats=Counter();records=[]
    for i,(r,a) in enumerate(dev()):
        z=[dec(v,r) for v in layers(i)]
        e=events(13)[i];assert e['image']==r['id']
        early,late=[{int(k):s for k,s in e['paths'][n].items()} for n in (2,5)]
        b,y,_=objects(i)
        io=np.stack([ious(u[:,2:],b) for u in z])
        rec=[]
        for j in range(len(a)):
            top=io[:,:,j].max(1)
            if j in late and j not in early:
                stats['recovered']+=1;stats['newGeom']+=int(top[2]<.5)
            if j not in late and j not in early:
                stats['bothMiss']+=1;stats['neverGeom']+=int(max(top)<.5)
            if j in early:
                s=early[j];stats['initial']+=1
                if io[-1,s,j]<.5:
                    stats['slotIoULost']+=1;stats['replacement50']+=int(j in late)
                if e['reasons'].get(str(j))=='geometry':
                    stats['geometry']+=1
                    t=next((t for t in range(3,6) if io[t,s,j]<.5),6)
                    stats['before']+=int(top[t]>=.5)
                    stats['firstStepDown']+=int(io[3,s,j]<io[2,s,j])
                    stats['lostAtEnd']+=int(top[5]<.5)
            else:s=None
            rec.append([j,top,io[:,s,j] if s is not None else None,early.get(j),late.get(j)])
        emit('layer',step=i,image=r['id'],best_originalSlot_early_late=rec)
    assert stats['recovered']==47 and stats['bothMiss']==358 and stats['geometry']==12
    return dict(stats)

def M11():
    pools=defaultdict(list);lines=[];reuse=np.zeros((4,6),int)
    for i,(r,a) in enumerate(dev()):
        y,g,size=truth(r,a);near,_,d=relation(y,g,r)
        e=events(13)[i];z=layers(i);p=dec(z[2],r);q=dec(z[5],r)
        box,_,_=objects(i);io=ious(p[:,2:],box)
        row=[]
        for k,s in e['paths'][2].items():
            j=int(k);small=size[j]==0;lost=k not in e['paths'][5]
            shift=norm(q[s,2:]-p[s,2:])/2
            key=(int(y[j]),int(near[j]),len(y)//5,int(io[s,j]*5))
            pools[key].append([i,small,lost,shift])
            row.append([key,small,lost,shift]);lines.append([small,lost,near[j]])
        for t,n in enumerate([24,25,26,27]):
            x=events(n)[i];targets={s:int(h) for h,s in x['reassigned'].items()}
            for j in x['hidden']:
                k=targets.get(x['orig'][str(j)]);f=int(near[j]);reuse[t,f]+=1
                if k is not None:
                    reuse[t,2+f]+=1;reuse[t,4]+=int(d[j,k]<=1 and y[j]==y[k]);reuse[t,5]+=int(d[j,k]<=1)
        emit('risk',step=i,samples=row,cumulative=reuse)
    data=np.zeros((256,4))
    for v in pools.values():
        w=np.bincount([int(b) for _,b,_,_ in v],minlength=2)
        for i,s,x,_ in v:
            f=int(s);data[i,[f,f+2]]+=min(w)/w[f]*np.array([1,x])
    b=boot(data);diff=b[:,3]/b[:,1]-b[:,2]/b[:,0]
    v=np.array(lines,int)
    assert (v[:,0].sum(),v[:,0]@v[:,1])==(477,21)
    return dict(nonSmallSmall_drop=total(data),adjusted95=ci(diff),nearRates=[v[v[:,0]==k,2].mean() for k in range(2)],originalRemoval=reuse)

def M12():
    v=[]
    for i,(r,a) in enumerate(dev()):
        z=dec(layers(i)[-1],r);b,y,_=objects(i)
        m=events(14)[i]['matches']['same0.5']
        j=np.array(list(map(int,m)),int);s=np.array(list(m.values()),int)
        wh=b[:,2:]-b[:,:2];delta=np.c_[-wh,wh]*.025;grow=b+delta;shrink=b-delta
        scale=np.array([r['width'],r['height']]*2)
        keep=np.all((grow>=0)&(grow<=scale),1)[j]
        adj=[ious(z[s,2:],a[j]).diagonal()[keep] for a in [grow,shrink]]
        ratios=(z[s,4:]-z[s,2:])[keep].prod(1)/wh[j][keep].prod(1)
        sums=[sum(keep),sum(adj[0]-adj[1]),sum(ratios>1)]
        for t in np.linspace(.5,.95,10):sums.append(int(sum(adj[0]>=t))-int(sum(adj[1]>=t)))
        emit('locked',step=i,sizes=ratios,perTargetIoU=adj,sums=sums)
        v.append(sums)
    b=boot(v)
    return dict(totals=total(v),growMinusShrink95=ci(b[:,1]/b[:,0]),larger95=ci(b[:,2]/b[:,0]))

def M13():
    groups=[[] for _ in range(4)];rows=[]
    for i,(r,a) in enumerate(dev()):
        z=dec(layers(i)[-1],r)
        keep=events(16)[i]['kept_slots'];h,_=assign(z,i)
        gone=set(range(100))-set(keep);tp=gone&set(h);fp=gone-tp
        rank=np.argsort(np.argsort(-z[:,0],kind='stable'))
        rows.append([len(tp),len(fp),sum(rank[k]<10 for k in tp),sum(rank[k]<10 for k in fp)])
        for arm,remove in zip(groups,[set(),fp,tp,gone]):arm.append(z[[k for k in range(100) if k not in remove]])
        emit('removed',step=i,correct=list(sorted(tp)),other=list(sorted(fp)),front=rows[-1])
    return dict(removedTP_FP_top10TP_FP=total(rows),apnc_mean50_75=[score(v,i) for i,v in enumerate(groups)])

def M14():
    rows=[];pool=Counter()
    for i,(r,a) in enumerate(dev()):
        z=dec(layers(i)[-1],r);y,g,sz=truth(r,a)
        near,pair,_=relation(y,g,r)
        rank=np.argsort(-z[:,0],kind='stable');h=[]
        for k in [25,50,75,100]:
            p=assign(z[rank[:k]],i)[0]
            h.append(sum(set(j)<=set(p.values()) for j in pair))
        e=events(14)[i];assert h[-1]==e['both'] and h[-1]-h[1]==events(39)[i]['hurt']
        obs=[]
        for j,s in pairs(z,i).items():
            key=(len(y),int(y[j]),int(sz[j]),int(near[j]))
            obs.append((key,int(s not in rank[:50])));pool[key]+=1
        rows.append((h,int((z[:,0]>=.1).sum()),obs))
        emit('pair',step=i,both=h,density=rows[-1][1],targets=obs)
    h=np.array([r[0] for r in rows]);index=np.argsort([-r[1] for r in rows],kind='stable')
    k=np.zeros(256,int);k[index[:128]]=2
    delta=h[np.arange(len(k)),k]-h[:,1]
    data=np.zeros((256,4))
    for i,(_,_,obs) in enumerate(rows):
        for key,lost in obs:
            m=key[-1];w=min(pool[key[:-1]+(t,)] for t in [0,1])/pool[key]
            data[i,[m,m+2]]+=w*np.array([1,lost])
    b=boot(data)
    emit('allocate',order=index,k=25+25*k,change=delta)
    return dict(both=total(h),net=delta.sum(),gain=delta.clip(min=0).sum(),loss=-delta.clip(max=0).sum(),net95=ci(boot(delta,'density')),weighted=total(data),near95=ci(b[:,3]/b[:,1]-b[:,2]/b[:,0]))

if __name__=='__main__':run(globals()[mode])
