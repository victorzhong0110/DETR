"""Development-only paired tests with archived P128 calibration reference."""
from p_eval import *
from dev_official import label
from torchvision.ops import batched_nms

threshold=json.load(open(P['threshold']))['threshold']
probe=np.load(io.BytesIO(base64.b64decode(P['probe'].read_bytes())))['a']
assert probe.shape==(128,3) and probe[:,2].sum()==64
train=json.load(open(P['subset']))
people=defaultdict(bool)
for a in train['annotations']:
    if not a['iscrowd'] and a['category_id']==1:people[a['image_id']]=True
def scene(r,person):return [int(person),int(r['width']>=r['height'])]
a=np.column_stack([probe,[scene(r,people[r['id']]) for r in train['images'][512:]]])
controls=defaultdict(list)
arms=defaultdict(list)
for i,r in enumerate(rows):
    b,y,area=objects(r)
    layers=full(i,r)
    z=layers[-1]
    paths=[match(v,b,y,n=50) for v in layers]
    io=np.stack([iou(v[:,2:],b) for v in layers])
    lost=[]
    for j,k in paths[2].items():
        if (io[-1,:,j]>=.5).any():continue
        t=next(t for t in range(3,6) if io[t,k,j]<.5)
        ok=io[t,:,j]>=.5
        lost.append([j,k,t+1,int(ok.any()),int((ok&(layers[t,:,1]==y[j])).any()),int(j in paths[t])])
    controls['drop'].append([len(lost),sum(v[4] for v in lost),sum(v[3] for v in lost),sum(v[5] for v in lost)])
    m=match(z,b,y)
    js=np.array(list(m),int)
    ks=np.array(list(m.values()),int)
    wh=b[:,2:]-b[:,:2]
    delta=np.c_[-wh,wh]*.025
    grow,shrink=b+delta,b-delta
    keep=np.all((grow>=0)&(grow<=[r['width'],r['height']]*2),1)[js]
    adj=[iou(z[ks,2:],u[js]).diagonal()[keep] for u in (grow,shrink)]
    ratios=(z[ks,4:]-z[ks,2:4])[keep].prod(1)/wh[js][keep].prod(1)
    controls['size'].append([sum(keep),sum(ratios>1),sum(adj[0]-adj[1])])
    target,valid=label(z[:,2:],z[:,1],z[:,0],gt.imgToAnns[r['id']])
    neg=(target==0)&valid
    controls['tails'].append([len(y),sum(neg),sum(neg&(z[:,0]>threshold)),*scene(r,1 in y)])
    center=b[:,:2]+.5*wh
    dist=np.linalg.norm(center[:,None]-center,axis=2)
    near=((dist<=np.maximum(np.linalg.norm(wh,axis=1)[:,None],np.linalg.norm(wh,axis=1)))&(y[:,None]==y)&~np.eye(len(y),dtype=bool)).any(1)
    rank=np.argsort(np.argsort(-z[:,0],kind='stable'))
    groups=defaultdict(lambda:[[],[]])
    for j,k in m.items():
        groups[int(y[j]),int(area[j]>=1024)+int(area[j]>=9216)][int(near[j])].append(int(rank[k]>=50))
    paired=[np.mean(v)-np.mean(u) for u,v in groups.values() if u and v]
    if paired:controls['near'].append(np.mean(paired))
    emit('audit',step=i,image=r['id'],paths=paths,lost=lost,indices=js,slots=ks,keep=keep,ratio=ratios,iou=adj,tail=controls['tails'][-1],negative=neg,paired=paired)
    quota=unpack(P['cache']/('quota'+str(i)))
    for arm in quota.files:arms[arm].append(quota[arm])
    v=layers[2]
    controls['density'].append(int((v[:,0]>=.1).sum()))
    rank=np.argsort(-v[:,0],kind='stable')
    for k in [25,50,75]:
        vv=torch.tensor(v[rank[:k]])
        red=k-len(batched_nms(vv[:,2:]/torch.tensor([r['width'],r['height']]*2)+1,vv[:,0],vv[:,1].long(),.7))
        h=[len(match(arms[name+str(k)][i],b,y)) for name in ['top','distinct']]
        controls[str(k)].append([red,*h,h[1]-h[0]])
        emit('redundancy',step=i,k=k,data=controls[str(k)][-1])
ans={}
w=draw(len(rows))
for name in ['drop','size']:
    x=np.array(controls[name])
    t=w@x
    valid=t[t[:,0]>0]
    ans[name]=dict(total=t[0],images=int((x[:,0]>0).sum()),valid=len(valid)-1,interval=ci(valid[1:,1:]/valid[1:,:1]))
near=np.array(controls['near'])
nw=draw(len(near),'matched')
ans['near']=dict(n=len(near),events=np.count_nonzero(near),mean=near.mean(),interval=ci(nw[1:]@near/len(near)))
b=np.array(controls['tails'])
pw=draw(len(a),'probe_draw')
for detail in (0,1):
    def standard(x,v):
        cells=np.digitize(x[:,0],[4,10])
        if detail:cells=cells*4+x[:,3]*2+x[:,4]
        m=np.column_stack([cells==k for k in range(12 if detail else 3)])
        return v@m,v@(m*x[:,2:3])
    s,f=standard(a,pw)
    t,g=standard(b,w)
    common=(s[0]>0)&(t[0]>0)
    assert common.any()
    # Use the same common strata on each draw; drop empty-stratum replicates explicitly.
    ok=np.all((s[:,common]>0)&(t[:,common]>0),1)
    sw=s[ok][:,common]
    tw=t[ok][:,common]
    diff=g[ok][:,common]/tw-f[ok][:,common]/sw
    delta=np.column_stack([g[ok].sum(1)/len(b)-f[ok].sum(1)/len(a),
                          (sw*diff).sum(1)/sw.sum(1),(tw*diff).sum(1)/tw.sum(1)])
    pack('rate'+str(detail),probe=a,dev=b,common=common,valid=ok,delta=delta)
    ans['rate'+str(detail)]=dict(probe=s[0],dev=t[0],tails=[f[0],g[0]],n=len(delta)-1,delta=delta[0],interval=ci(delta[1:]))
for k in ['25','50','75']:
    red,x,y,d=np.array(controls[k]).T
    cut=np.median(red)
    hi,lo=d[red>cut],d[red<cut]
    if len(hi) and len(lo):
        v=draw(len(hi),'hi'+k)@hi/len(hi)-draw(len(lo),'lo'+k)@lo/len(lo)
        ans['K'+k]=dict(median=cut,n=[len(hi),len(lo)],events=[np.count_nonzero(hi),np.count_nonzero(lo)],net=[hi.sum(),lo.sum()],total=[x.sum(),y.sum()],diff=v[0],interval=ci(v[1:]))
    else:ans['K'+k]=dict(median=cut,n=[len(hi),len(lo)])
order=np.argsort(-np.array(controls['density']),kind='stable')
budget=np.full(len(rows),25)
budget[order[:len(rows)//2]]=75
for arm in ['top','distinct']:
    arms[arm+'D']=[arms[arm+str(k)][i] for i,k in enumerate(budget)]
case=[]
for i,r in enumerate(rows):
    b,y,area=objects(r)
    stats=[]
    for arm in ['top50','topD','distinct50','distinctD']:
        z=arms[arm][i]
        v=iou(z[:,2:],b)
        h=match(z,b,y)
        stats.append([len(h),len(match(z,b,y,.75)),sum((z[:,0]>=.5)&~((v>=.5)&(z[:,1,None]==y)).any(1))])
        if arm=='top50':before={j:v[k,j] for j,k in h.items()}
        if arm=='topD':after={j:v[k,j] for j,k in h.items()}
    gain=[after[j] for j in after.keys()-before.keys()]
    lost=[j for j,v in before.items() if v>=.75 and after.get(j,0)<.75]
    rec=np.array(stats)
    case.append([len(gain),sum(x<.6 for x in gain),len(lost),*(rec[1]-rec[0]),*(rec[3]-rec[2]-rec[1]+rec[0])])
    emit('changes',step=i,image=r['id'],budget=budget[i],stats=stats,before=before,after=after,gain=gain,lost=lost,case=case[-1])
x=np.array(case)
v=w@x
g=v[v[:,0]>0]
ans['cover']=dict(total=v[0],interval=ci(v[1:]),events=np.count_nonzero(x,axis=0),highLow=[x[budget==k].sum(0) for k in [75,25]],weakCI=ci(g[1:,1]/g[1:,0]))
metrics={}
samples={}
cat=[]
for arm in ['top50','topD','distinct50','distinctD']:
    m,ev=score(arms[arm],arm)
    metrics[arm]=m
    pr=ev.eval['precision'][:,:,:,0,-1]
    cat.append(np.array([r[r>=0].mean()*100 if (r>=0).any() else np.nan for r in pr.transpose(2,0,1)]))
    ap=bootstrap_ap(ev,w)
    assert abs(ap[0]-m['AP'])<1.e-6,(arm,ap[0],m)
    samples[arm]=ap
    pack(arm,ap=ap,bycat=cat[-1],categories=np.array(ev.params.catIds))
d=samples['distinctD']-samples['distinct50']-samples['topD']+samples['top50']
by=cat[3]-cat[2]-cat[1]+cat[0]
loo=[np.nanmean(np.delete(by,i)) for i in range(len(by))]
ans['quota']=dict(metrics=metrics,apInteraction=d[0],ci=ci(d[1:]),leaveOne=[min(loo),max(loo)])
if 'early' in P:
    joined=defaultdict(list)
    for f in sorted(P['early'].glob('events-*.jsonl')):
        for e in map(json.loads,f.open()):
            if e['phase']=='audit':
                lost=e['lost']
                joined['drop'].append([len(lost),sum(v[4] for v in lost),sum(v[3] for v in lost),sum(v[5] for v in lost)])
                joined['size'].append([len(e['ratio']),sum(np.array(e['ratio'])>1),np.subtract(*e['iou']).sum()])
                if e['paired']:joined['near'].append(np.mean(e['paired']))
            if e['phase']=='redundancy':
                joined[str(e['k'])].append(e['data'])
    assert len(joined['drop'])==len(joined['25'])==256
    joint={}
    for name in ['drop','size','near']:
        x=np.array(joined[name]+controls[name])
        v=draw(len(x),'joint'+name)@x
        if name=='near':
            joint[name]=dict(n=len(x),events=np.count_nonzero(x),mean=x.mean(),ci=ci(v[1:]/len(x)))
        else:
            keep=v[v[:,0]>0]
            joint[name]=dict(total=v[0],images=np.count_nonzero(x[:,0]),ci=ci(keep[1:,1:]/keep[1:,:1]))
    for k in ['25','50','75']:
        hi=[]
        lo=[]
        for part in (joined[k],controls[k]):
            red,_,_,d=np.array(part).T
            hi.extend(d[red>np.median(red)])
            lo.extend(d[red<np.median(red)])
        v=draw(len(hi),'jh'+k)@np.array(hi)/len(hi)-draw(len(lo),'jl'+k)@np.array(lo)/len(lo)
        joint['K'+k]=dict(n=[len(hi),len(lo)],events=[np.count_nonzero(hi),np.count_nonzero(lo)],diff=v[0],ci=ci(v[1:]))
    ans['pooled']=joint
report(ans)
