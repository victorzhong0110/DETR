"""Additional controls on fixed COCO detector outputs. Only via ledger.py."""
from resolution_core import *

def M01():
    # Delete one target at a time to distinguish the receiver from the removed target.
    rows=[]
    for i,((r,a),z) in enumerate(zip(database(),raw640())):
        y,g,sz=truth(r,a);near,pairs,d=relation(y,g,r)
        cost=geo(z[:,92:].astype(float),g)[0]-softmax(z[:,:92],1)[:,y]
        k=solve(cost);log=[];v=np.zeros(6,int)
        for j in range(len(y)):
            keep=np.delete(np.arange(len(y)),j)
            to=keep[np.where(solve(cost[:,keep])==k[j])[0]]
            v[int(near[j])]+=1
            if len(to):
                u=int(to[0]);v[2+int(near[j])]+=1
                v[4]+=int(y[j]==y[u] and d[j,u]<=1);v[5]+=int(d[j,u]<=1)
                log.append([j,int(k[j]),u,d[j,u],y[j]==y[u]])
        rows.append(v);emit('deletion',step=i,image=r['id'],counts=v,recipients=log)
    b=boot(rows);diff=b[:,3]/b[:,1]-b[:,2]/b[:,0]
    return dict(isolated_near_reusedIso_reusedNear_sameNear_anyNear=total(rows),difference95=ci(diff),eventImages=sum(a[2]+a[3]>0 for a in rows))

def M02():
    # Matched rank penalty conditional on number, category, and GT area group.
    records=[];counts=[]
    for i,((r,a),z) in enumerate(zip(database(),raw640())):
        y,g,sz=truth(r,a);near,pairs,_=relation(y,g,r)
        p=softmax(z[:,:92],1);io=geo(z[:,92:].astype(float),g)[1]
        j,k=same(io,p,y)
        order=np.argsort(-p[:,:91].max(1),kind='stable');rank=np.argsort(order)
        line=[[int(y[t]),len(y),int(sz[t]),int(near[t]),int(rank[s]+1)] for t,s in zip(j,k)]
        records.append(line)
        h=[]
        for budget in (25,50,75,100):
            jj,_=same(io[order[:budget]],p[order[:budget]],y) if len(y)<=budget else ([],[])
            if len(y)>budget:
                m=order[:budget];mat=(io[m]>=.5)&(p[m,:91].argmax(1)[:,None]==y)
                l,t=linear_sum_assignment(-mat.astype(float)*(101+io[m]));jj=t[mat[l,t]]
            h.append(sum(set(pair)<=set(jj) for pair in pairs))
        counts.append(h+[int((p[:,:91].max(1)>=.1).sum())])
        emit('ranks',step=i,image=r['id'],pairs=pairs,representatives=line,both=h,density=counts[-1][-1])
    pool=Counter()
    for line in records:
        for c,n,s,f,r in line:pool[(c,n,s,f)]+=1
    data=[]
    for line in records:
        row=np.zeros(4)
        for c,n,s,f,r in line:
            a,b=(pool[(c,n,s,w)] for w in range(2))
            if a*b:row+=min(a,b)/[a,b][f]*np.array([1-f,f,(r>50)*(1-f),(r>50)*f])
        data.append(row)
    d=boot(data);gap=d[:,3]/d[:,1]-d[:,2]/d[:,0]
    h=np.array(counts);idx=np.argsort(-h[:,4],kind='stable');adjust=np.r_[np.ones(320,int)*2,np.zeros(320,int)]
    fixed=h[:,1];flex=h[idx,adjust];delta=flex-fixed[idx]
    emit('allocate',imageOrder=idx,difference=delta,quota=25+25*adjust)
    return dict(weighted=total(data),nearMinusIsolated95=ci(gap),both25_50_75_100=h[:,:4].sum(0),bothBalanced=flex.sum(),gain=delta.clip(min=0).sum(),loss=-delta.clip(max=0).sum(),net95=ci(boot(delta,'quota')))

def M03():
    a=np.concatenate([np.load(folder(69)/f'samples-{i}.npy') for i in range(0,640,160)])
    s,t,mask=a.transpose(2,0,1);mask=mask.astype(bool);x=logit(np.clip(s,1e-15,1-1e-15))
    z=raw640();c=z[:,:,:91].argmax(2);areas=[]
    for (r,_),d in zip(database(),z):areas.append(d[:,94:].prod(1)*r['width']*r['height'])
    size=np.digitize(areas,[1024,9216])
    def balance(g):
        h=np.bincount(g[:512][mask[:512]])
        return 1/np.maximum(np.r_[h,np.ones(92)][g],1)
    answers={}
    for k,w in [('base',np.ones_like(s)),('equalClass',balance(c)),('equalSize',balance(size)),('halfNegative',np.where(t==0,.5,1.))]:
        b=brentq(lambda u:((expit(x[:512]+u)-t[:512])*mask[:512]*w[:512]).sum(),-30,30)
        q=x[512:]+b
        diff=(np.logaddexp(0,q)-q*t[512:]-(np.logaddexp(0,x[512:])-x[512:]*t[512:]))*mask[512:]
        answers[k]=[b,diff.sum()/mask[512:].sum()]
        emit('calibration',arm=k,intercept=b,lossDelta=diff.sum(1),counts=mask[512:].sum(1))
    assert abs(answers['base'][0]+2.40583)<1e-4
    return answers

def M04():
    a=np.load(io.BytesIO(base64.b64decode((folder(203)/'gradient.b64').read_bytes())))
    v=a['byImage'][:,0,92:];n=np.array([len(t) for _,t in database()[:128]])
    stats=[];orig=[]
    for i,k in enumerate(a['order']):
        g=v[k];m=n[k];base=g.mean(0);batch=m@g/max(m.sum(),1)
        heavy=m>m.mean()
        if not heavy.any() or norm(g[heavy].sum(0))==0:continue
        delta=cos(batch,g[heavy].sum(0))-cos(base,g[heavy].sum(0))
        stats.append(delta);orig.append(cos(base,batch))
        emit('directions',step=i,images=k,counts=m,delta=delta,toHeavy=g[heavy].sum(0),before=base,after=batch)
    return dict(n=len(stats),positive=sum(x>0 for x in stats),median=np.median(stats),ci=ci(boot(stats)/len(stats)),beforeAfter=np.median(orig))

def M05():
    # Evaluate the training gradient, not the cosine of post-update parameters.
    h=np.concatenate([np.load(f) for f in sorted(folder(68).glob('hidden-*.npy'))]).astype(float)
    z=np.concatenate([np.load(f) for f in sorted(folder(68).glob('output-*.npy'))]).astype(float)
    gradients=[]
    for i,(r,a) in enumerate(ground()):
        y,g,_=truth(r,a);p=softmax(z[i,:,:92],1);k=solve(geo(z[i,:,92:],g)[0]-p[:,y])
        t=np.full(100,91);t[k]=y
        delta=(p-np.eye(92)[t])*np.where(t[:,None]==91,.1,1)
        gradients.append(delta.T@np.c_[h[i],np.ones(100)])
    probes=np.array(gradients).reshape(8,16,-1).sum(1)
    output=[]
    for j,r in enumerate(summary(79)['rows']):
        if not r['changed']:continue
        scores=[]
        for n in [79,80]:
            x=np.load(folder(n)/f'state-{j}.npy')[1].astype(float).ravel()
            scores.append([cos(x,v) for v in probes]+[cos(x,probes.sum(0))])
        gap=np.subtract(scores[1],scores[0]);output.append(gap)
        emit('cosine',step=j,optimal=scores[0],alternate=scores[1],differences=gap)
    d=np.array(output);assert d.shape==(5,9)
    return dict(full=d[:,-1],positive=(d[:,:8]>0).sum(1),mean=d[:,-1].mean())

def M06():
    # Redundancy at the detector endpoint. The GT overlap graph is computed before assignment.
    rows=[]
    for i,((r,ann),a,b) in enumerate(zip(ground(),unpack(176,'probe'),unpack(177,'probe'),strict=True)):
        y,g,_=truth(r,ann);t=corners(g)*([r['width'],r['height']]*2)
        u,v=[((ious(z[:,2:],t)>=.5)&(z[:,1,None]==y)).sum(0) for z in [a,b]]
        x,h=set(match(a,ann)),set(match(b,ann));new=v>u
        row=[len(x),len(h),len(ann)-len(x),sum(u==0),sum((u==0)&(v>0)),sum(new),sum(new&(u>0)),len(h-x),len(x-h)]
        emit('coverage',step=i,image=r['id'],k1=u,k5=v,changed=[sorted(h-x),sorted(x-h)])
        rows.append(row)
    s=total(rows);assert tuple(s[:2])==(613,613)
    return dict(first_second_missed_noBox_recovered_growing_alreadyCovered_gained_lost=s,changedImages=sum(v[7]+v[8]>0 for v in rows))

def M07():
    groups=[150,151,153,152]
    scores=[prepare_ap(unpack(n,'probe32')) for n in groups]
    observed=[ap(x) for x in scores]
    assert max(abs(y-summary(n)['32']['AP']) for n,y in zip(groups,observed))<.001
    diff=[]
    for i in range(128):
        r=[ap(x,i) for x in scores];diff.append(r[0]+r[3]-r[1]-r[2])
        emit('omit',step=i,aps=r,interaction=diff[-1])
    curves=[]
    for n in groups:
        q=events(n,'feature_loss');curves.append([[e['neck'],e['encoder']] for e in q])
    curves=np.asarray(curves);assert curves.shape==(4,128,2)
    delta=curves[1]-curves[0]
    emit('same_examples',arms=groups,loss=curves)
    return dict(AP=observed,jackknife=[min(diff),max(diff),sum(x>0 for x in diff)],neckOnlyMinusNone=delta[4:].mean(0),encoderDecreases=(delta[4:,1]<0).sum())

def M08():
    # Geometric teacher improvement for the same target, compared with shared movement.
    z,t=[np.concatenate([unpack(94,'cache'+str(j),key) for j in range(4)]) for key in ('z','third')]
    rows=[]
    for i,(r,ann) in enumerate(ground(True)):
        y,g,sz=truth(r,ann);scale=[r['width'],r['height']]*2
        a,b=match(t[i],ann),match(z[i],ann)
        for j in sorted(a.keys()&b.keys()):
            x=t[i,a[j],2:]/scale;u=z[i,b[j],2:]/scale
            gt=corners(g[j:j+1])
            if ious(u[None],gt)[0,0]<=ious(x[None],gt)[0,0]:continue
            cx=lambda w:np.r_[(w[:2]+w[2:])/2,w[2:]-w[:2]]
            v=cx(x);d=np.sign(cx(u)-v)*v*(1-v)
            rows.append([i,j,v,d,g[j]])
    shared=total([a[3] for a in rows]);shared/=norm(shared)
    values=[]
    for i,j,v,d,g in rows:
        if norm(d)==0:continue
        def error(change):return abs(expit(logit(np.clip(v,1e-7,1-1e-7))+.003*change)-g).sum()
        orig=error(0);delta=[error(d/norm(d))-orig,error(shared)-orig]
        emit('movement',step=i,target=j,delta=delta,teacher=d,shared=shared)
        values.append(delta)
    x=np.array(values)
    return dict(n=len(x),meanDelta=x.mean(0),improved=(x<0).sum(0))

if __name__=='__main__':run(globals()[mode])
