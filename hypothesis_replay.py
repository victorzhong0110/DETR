"""Paired replays of sealed outputs. Each protocol is a separate ledger invocation."""
import sys,json,io,base64,zlib
from pathlib import Path
from collections import Counter,defaultdict
from decimal import Decimal
from functools import lru_cache
import numpy as np
from scipy.special import softmax,logit,expit
from scipy.optimize import linear_sum_assignment,brentq
from experiment_log import active,emit,native

root=active()
plan=json.loads((root/'plan.json').read_bytes())
mode=sys.argv[1]
assert mode==plan['protocol']
out=root/'outputs'
rng=np.random.default_rng(plan['seed'])
def folder(n): return Path(plan['inputs']['r'+str(n)])
def summary(n): return json.loads((folder(n)/'summary.json').read_bytes())
@lru_cache(None)
def events(n,phase=None):
    return [e for p in sorted(folder(n).glob('events-*.jsonl')) for e in map(json.loads,p.open()) if not phase or e['phase']==phase]
def unpack(n,name,key='z'):
    raw=b''.join(f.read_bytes() for f in sorted(folder(n).glob(name+'.*.b64')))
    return np.load(io.BytesIO(zlib.decompress(base64.b64decode(raw))))[key]
def dump(name,**data):
    buf=io.BytesIO()
    np.savez_compressed(buf,**data)
    (out/(name+'.b64')).open('xb').write(base64.b64encode(buf.getvalue()))
def total(x): return np.sum(x,axis=0)
def norm(x): return np.linalg.norm(x)
def cos(x,y):
    t=norm(x)*norm(y)
    return np.dot(x,y)/t if t else None
def ci(v): return np.quantile(v,[.025,.975])
def paired(*rows):
    for r in zip(*rows,strict=True):
        assert len({e['image'] for e in r})==1
        yield r
def ground(train=False):
    data=json.loads((folder(48)/'subset.json').read_bytes())
    ann=defaultdict(list)
    for a in data['annotations']:
        if a['area']>0 and not a['iscrowd']: ann[a['image_id']].append(a)
    return [(r,ann[r['id']]) for r in (data['images'][:128] if train else data['images'][512:])]
def ious(x,y):
    u=x[:,None,:]
    area=lambda b:(b[...,2:]-b[...,:2]).clip(min=0).prod(-1)
    inter=(np.minimum(u[...,2:],y[...,2:])-np.maximum(u[...,:2],y[...,:2])).clip(min=0).prod(-1)
    return inter/np.maximum(area(u)+area(y)-inter,1e-16)
def match(z,ann):
    boxes=np.array([a['bbox'] for a in ann],np.float32).reshape(-1,4)
    boxes[:,2:]+=boxes[:,:2]
    io=ious(z[:,2:],boxes)
    good=(io>=.5)&(z[:,1,None]==np.array([a['category_id'] for a in ann]))
    a,b=linear_sum_assignment((101+io)*good,maximize=True)
    return {int(j):int(i) for i,j in zip(a,b) if good[i,j]}
def compare(arms,check=None):
    hits=[];sets=[]
    for i,(r,ann) in enumerate(ground()[:len(arms[0])]):
        pairs=[match(x[i],ann) for x in arms]
        emit('gt',step=i,image=r['id'],pairs=pairs)
        sets.append([set(p) for p in pairs])
        hits.append([len(p) for p in pairs])
    h=np.asarray(hits)
    if check is not None: assert np.array_equal(h.sum(0),check),(h.sum(0),check)
    return dict(hits=h.sum(0),gain=total([[len(b-a) for b in bs] for a,*bs in sets]),
                lost=total([[len(a-b) for b in bs] for a,*bs in sets]),win=(h>h[:,0:1]).sum(0),loss=(h<h[:,0:1]).sum(0))
def logits(index):
    n=9 if index<8 else 10 if index<96 else 11 if index<176 else 12
    return np.load(folder(n)/f'{index:03}.npy')[-1]
def L01():
    count=Counter(); by=[];layers=[32,33,34,35,36,14]
    for i,(e,*ls) in enumerate(paired(events(13),*[events(n) for n in layers])):
        assert all(a['gt']==e['gt'] for a in ls)
        s=[set(x['matches']['same0.5']) for x in ls];a=[set(x['matches']['any0.5']) for x in ls]
        early,late=map(set,[e['paths'][2],e['paths'][5]])
        key={}
        for j in late-early:
            key[j]='rank' if j in s[2] else 'class' if j in a[2] else 'unpaired'
        for j in set(map(str,range(len(e['gt']))))-early-late:
            key[j]='hidden' if j in s[2]|s[5] else 'transient' if any(j in v for v in s) else 'anyOnly' if any(j in v for v in a) else 'never'
        count.update(key.values())
        hist=np.array([len(e['earlier_better']),sum(bool(v) for v in e['earlier_better'].values())]+[sum(l in v for v in e['earlier_better'].values()) for l in range(1,6)])
        by.append(hist)
        emit('path',step=i,image=e['image'],partition=key,counts=hist,lost=e['reasons'])
    assert sum(count.values())==405 and total(by)[0]==1539 and total(by)[1]==569
    return dict(types=count,terminal_union_L1to5=total(by),halves=[total(by[:128]),total(by[128:])])
def L02():
    result={};pairs=[]
    for e in events(22):
        if 'gap' in e:
            assert sum(v!=e['next'][k] for k,v in e['orig'].items())==e['changed']
            pairs.append([e['per_gt']<=.13517,e['changed']])
            emit('alternate',step=e['step'],changed=e['changed'],perGT=e['per_gt'])
    result['allSingle']=sum(k==1 for _,k in pairs);result['nearFrequency']=dict(Counter(k for b,k in pairs if b))
    for n in [24,25,26,27]:
        x=[]
        for e in events(n):
            absorbed=[j for j in e['hidden'] if e['orig'][str(j)] in e['reassigned'].values()]
            row=[len(e['hidden']),len(absorbed),len(e['flipped']),sum(a<0<b for a,b in e['gradients'])]
            x.append(row);emit('delete',arm=n,step=e['step'],counts=row)
        result[str(n)]=total(x)
    for u,v in [(28,29),(30,31)]:
        d=[a['switched']-b['switched'] for a,b in paired(events(u),events(v))]
        emit('geo',arms=[u,v],delta=d);result[f'{u}-{v}']=[sum(d),int(min(sum(d)-np.array(d))),int(max(sum(d)-np.array(d)))]
    return result
def losses(s,t):
    return np.stack([(s-t)**2,-np.log(np.clip(np.where(t,s,1-s),1e-15,1))],-1)
def ece(s,t,k=10):
    return np.abs(np.bincount(np.minimum((s*k).astype(int),k-1),weights=s-t)).sum()/len(t)
def L03():
    images=json.loads((folder(4)/'images.json').read_bytes())[128:]
    blocks=[];ds=[]
    for j,rows in enumerate(paired(*[events(n,'mapped') for n in range(18,22)])):
        x=rows[0];r=images[j];assert r['id']==x['image']
        assert all(t['valid']==x['valid'] and t['target']==x['target'] for t in rows)
        p=logits(j+128);probs=softmax(p[:,:92],1)[:,:91]
        assert np.allclose(probs.max(1),x['scores'],atol=1e-7)
        sz=np.digitize((p[:,94:].astype(float)*[r['width'],r['height']]).prod(1),[1024,9216])
        block=np.column_stack([np.full(100,j),probs.argmax(1),sz,x['target']]+[t['scores'] for t in rows])[x['valid']]
        blocks.append(block);y=block[:,3];u,v=block[:,4:6].T
        row=[len(y),*(losses(v,y)-losses(u,y)).sum(0)]
        ds.append(row);emit('scores',step=j,image=r['id'],lossDelta=row)
    img,c,sz,y,s,m,g,f=np.concatenate(blocks).T
    seed=rng.integers(0,128,(2000,128),dtype=np.uint8);z=np.array(ds)[seed].sum(1)
    boot=z[:,1:]/z[:,:1];dump('boot',draw=seed,difference=boot)
    assert abs(ece(s,y)-summary(18)['ECE'])<1e-10
    pairs=np.zeros((2,4),int)
    for i in np.where(y==1)[0]:
        sel=(c==c[i])&(img!=img[i])&(y==0)&(s<s[i])
        for k,flag in enumerate([sz==sz[i],sz!=sz[i]]):
            j=sel&flag
            pairs[k]+=[j.sum(),(j&(f>f[i])).sum(),(j&(f==f[i])).sum(),(j&(g>g[i])).sum()]
    threshold=summary(18)['threshold_exclusive'];crit=summary(20)['threshold_exclusive']
    sel=(g>crit)|((g==crit)&(s>threshold))
    return dict(ece=[[ece(w,y,k) for k in (5,10,20,40)] for w in [s,m]],scores=[losses(w,y).mean(0) for w in [s,m]],
                diffCI=np.quantile(boot,[.025,.975],axis=0),pairsSameCross=pairs,tieTPFP=[sum(y[sel]),sum(1-y[sel])],rawTP=summary(18)['TP'],globalTP=summary(20)['TP'])
def L04():
    a=np.concatenate([np.load(folder(69)/f'samples-{i}.npy') for i in range(0,640,160)])
    s,t,mask=a.transpose(2,0,1);mask=mask.astype(bool);x=logit(np.clip(s,1e-15,1-1e-15))
    def fit(ix):
        keep=mask[ix];u=x[ix][keep];v=t[ix][keep]
        return brentq(lambda b:np.mean(expit(u+b)-v),-30,30)
    b=fit(slice(0,512));p=[s,expit(x+b)]
    for n in (75,77,78):
        w=summary(n)['weight'];p.append(expit(x*np.exp(w[0])+w[1]))
    result=dict(intercept=b,by128=[fit(slice(j,j+128)) for j in range(0,512,128)])
    for i in range(512,640):
        emit('probe',step=i,valid=mask[i].sum(),loss=[losses(w[i][mask[i]],t[i][mask[i]]).sum(0) for w in p])
    for k,g in [('all',s>=0),('low',s<.1),('middle',(s>=.1)&(s<.9)),('high',s>=.9)]:
        z=mask&g;z[:512]=False
        result[k]=[int(z.sum()),[[ece(w[z],t[z]),losses(w[z],t[z])[:,1].mean(),(w[z]-t[z]).mean()] for w in p]]
    return result
def L05():
    data=defaultdict(list);lab=events(18,'mapped')
    for i,(base,*arms) in enumerate(paired(*[events(n) for n in [14,16,17,37,38,39]])):
        for x in arms:
            drop=[s for s in base['kept_slots'] if s not in x['kept_slots']]
            rank=[base['kept_slots'].index(k)+1 for k in drop]
            y=lab[i-128] if i>=128 else None
            if y: assert y['image']==x['image']
            row=[len(drop),sum(r<=10 for r in rank),sum(r<=50 for r in rank),
                sum(y['target'][s] for s in drop if y['valid'][s]) if y else 0,
                sum(1-y['target'][s] for s in drop if y['valid'][s]) if y else 0,x['both'],x['hurt']]
            emit('drop',arm=x['phase'],step=i,counts=row,hasLabels=y is not None)
            data[x['phase']].append(row)
            if x['phase']=='top50': data['GT10+' if x['gt_count']>=10 else 'GT0-9'].append(row)
    return {k:total(v) for k,v in data.items()}

def L06():
    q=[];res={}
    for i,(a,b,c) in enumerate(paired(events(47,'tail'),events(53,'tail'),events(34)[:64])):
        reps=set(c['matches']['same0.5'].values())
        m,n=set(a['slots']),set(b['slots']);x,y=set(a['new']),set(b['new'])
        v=[len(n-m),len((n-m)&reps),len((m-n)&reps),len(y-x),len(x-y)]
        q.append(v);emit('replacement',step=i,counts=v,gain=sorted(y-x),loss=sorted(x-y))
    res['swap_inRep_outRep_gain_loss']=total(q)
    for n in (54,62,64):
        z=np.concatenate([np.load(f) for f in sorted(folder(n).glob('block*.npy'))])[:,-1]
        scores=softmax(z[:,:,:92],axis=2)[:,:,:91]
        results=[]
        for j,(a,b) in enumerate(paired(events(n,'tail'),events(14)[:32])):
            top=b['kept_slots'][:10]
            cur=np.argsort(-scores[j].max(1),kind='stable')[:10]
            v=[len(set(cur)&set(top)),a['counts']['lost'],a['counts']['new'],a['counts']['dup1']]
            results.append(v);emit('attention',step=j,arm=n,counts=v)
        res[str(n)]=total(results)
    for n in (98,103,108):
        b=[]
        for x,y in paired(events(n,'intervene'),events(n,'eval')):
            row=[*x['coverage'][0],y['hit']]
            emit('grid',arm=n,step=x['step'],values=row);b.append(row)
        res[str(n)]=total(b)
    return res
def L07():
    b=b''.join(f.read_bytes() for f in sorted(folder(174).glob('draws-*.b64')))
    d=np.load(io.BytesIO(base64.b64decode(b)))
    q=np.array([x['k']==75 for x in events(126,'budget')])
    assert q.sum()==32
    gt=d['gt'];res={}
    groups=[np.where(gt==v)[0] for v in np.unique(gt)]
    masks=np.tile(q,(10000,1))
    for ix in groups:
        masks[:,ix]=rng.permuted(masks[:,ix],axis=1)
    assert (masks.sum(1)==32).all()
    res['exchangeableImages']=sum(len(ix) for ix in groups if np.ptp(q[ix].astype(int)))
    draws={}
    for name in ['top','distinct']:
        a=d[name+'25'];b=d[name+'75'];fixed=d[name+'50']
        high=np.where(q[:,None],b,a)
        obs=high.sum(0);values=a[:,0].sum()+masks@(b[:,0]-a[:,0])
        assert obs[0]==summary(126 if name=='top' else 175)['hits']
        draws[name]=values
        res[name]=dict(observed=obs,mean=values.mean(),interval=ci(values),tail=int((values>=obs[0]).sum()),inHighLow=[(high-fixed)[flag].sum(0) for flag in (q,~q)])
        for j in range(64):emit('quota',step=j,rule=name,high=q[j],n=gt[j],marginal=b[j]-a[j],delta=high[j]-fixed[j])
    for k in ['25','50','75']:
        v=d['distinct'+k][:,0]-d['top'+k][:,0];jack=v.sum()-v
        res[k]=[v.sum(),min(jack),max(jack),sum(jack==0)]
        emit('jackknife',K=k,delta=v,without=jack)
    dump('conditional',masks=np.packbits(masks,axis=1),**draws)
    return res
def L08():
    timing=defaultdict(list);counts=Counter();comp=[];times=defaultdict(list);cuts=Counter()
    for e in events(173,'timing'):
        if not e['warmup']:timing[e['image']].append(e)
    opts=events(155,'option')
    for i,(e,gt,den,rot,hs,lo,all4) in enumerate(paired(events(155,'oracle'),events(14)[:64],*[events(n,'eval') for n in [132,130,131,129,133]])):
        group=opts[i*5:(i+1)*5];assert [x['k'] for x in group]==list(range(5))
        v=[set(x['matched']) for x in group]
        c=[events(n,'choice')[i]['views'][-1] for n in [132,130,131]]
        assert [len(v[j]) for j in c]==[x['hit'] for x in (den,rot,hs)] and len(v[0])==lo['hit']
        gain=v[e['selected']]-v[0];loss=v[0]-v[e['selected']]
        if e['gain']==0:
            counts['exchange' if gain else 'same']+=1
            if len(v[0])==lo['n']:counts['saturated']+=1
            if any(z-v[0] for z in v[1:]):counts['someNewInAnyWindow']+=1
        a,b=timing[e['image']];t={x['arm']:x for x in [a,b]}
        ratio=t['crop']['ns']/t['full']['ns'];times[a['arm']].append(ratio)
        cut=set(t['crop']['truncated']);discard=v[0]-v[c[0]]
        for j in v[0]:cuts[('cut' if gt['gt'][j] in cut else 'other')+('Lost' if j in discard else 'Kept')]+=1
        row=[len(v[c[0]]-v[c[1]]),len(v[c[1]]-v[c[0]]),int(c[0]==c[1]),all4['hit']-lo['hit']]
        comp.append(row);emit('window',step=i,choice=c,oracleGain=sorted(gain),oracleLoss=sorted(loss),relative=row,ratio=ratio,first=a['arm'])
    assert counts['same']+counts['exchange']==45
    return dict(zero=counts,cut=cuts,densityOnly_rotateOnly_sameWindow_all4Delta=total(comp),timing={k:[len(v),np.median(v),np.mean(np.array(v)<1)] for k,v in times.items()})
def L09():
    h=unpack(128,'history','states')
    rows=[]
    for i,v in enumerate(h):
        row=[norm(v[0,:256]),norm(v[0,256:259]),norm(v[0,259:]),norm(v[2,:256]),norm(v[2,256:259])]
        rows.append(row);emit('gate',step=i+1,norms=row)
    z=[unpack(n,'probe32') for n in [96,102,121,128,137,148]]
    ans=[]
    for i,x in enumerate(z[1:]):
        y=x-z[0];delta=np.column_stack([np.mean(abs(y[:,:,0]),1),np.sum(y[:,:,1]!=0,1),np.mean(abs(y[:,:,2:]),(1,2))])
        ans.append(delta.mean(0));emit('effect',branch=i,delta=delta)
    return dict(first=rows[0],median= np.median(rows[1:],0),last=rows[-1],prediction=ans)
def L10():
    counts=Counter();weights=[]
    for i,(a,b,c,d) in enumerate(paired(*[events(n,'match') for n in (162,163,164,165)])):
        small=np.array(a['small'],bool)
        assert all(np.array_equal(small,v['small']) for v in [b,c,d])
        flip=np.array(b['slots'])!=np.array(b['baseline']);reject=~np.array(d['accepted'],bool)
        for k,mask in [('small',small),('rest',~small)]:
            counts[k]+=int(mask.sum());counts[k+'Flip']+=int((mask&flip).sum());counts[k+'Drop']+=int((mask&reject).sum())
        m=len(small);r=reject.sum()
        if r:
            w=[(10+.9*m)/(10+.9*(m-r)),m/(m-r) if m>r else None]
            weights.append(w);emit('factor',step=i,targets=m,rejected=r,multiplier=w)
    a,b=[unpack(n,'history','steps')[:,0] for n in (162,164)]
    angles=[]
    for i,(x,y) in enumerate(zip(a,b)):
        row=[cos(x,y),cos(x[92:],y[92:]),norm(x[92:]),norm(y[92:])]
        angles.append(row);emit('direction',step=i,stats=row)
    return dict(counts=counts,reweighted=len(weights),allRemoved=sum(y is None for x,y in weights),medianCE=np.median([x for x,y in weights]),medianReg=np.median([y for x,y in weights if y]),initial=angles[0],medians=np.median(angles,0))
def L11():
    v=[]
    for a,b,c in zip(*[events(n,'one_step') for n in (79,80,81)],strict=True):
        assert a['train']==b['train']==c['train'] and a['probe']==b['probe']==c['probe']
        d=b['difference']-a['difference'];emit('swap',step=a['step'],change=d,active=bool(a['changed']))
        if a['changed']:v.append(d)
        else:assert d==0
    pools=[np.array([z[1] for z in e['items']]) for e in events(161,'pool')]
    def split(t):
        return [sum(len(x)==0 for x in pools),sum(len(x)>0 and all(x<=t) for x in pools),sum(len(x)>0 and all(x>t) for x in pools),sum(any(x<=t) and any(x>t) for x in pools)]
    z=[]
    for t in np.unique(np.concatenate(pools)):
        row=split(t);z.append(row[-1]);emit('threshold',value=t,counts=row)
    short=[]
    for a,b in zip(events(120,'quota'),events(123,'quota'),strict=True):
        assert b['count']==min(a['count'],b['available'])
        short.append(a['count']-b['count']);emit('available',step=a['step'],gap=short[-1])
    return dict(swap=v,without=(sum(v)-np.array(v))/(len(v)-1),pool=split(.13517),upper=max(z),limited=sum(x>0 for x in short),deficit=sum(short))

def L12():
    res={}
    for n,m in [(139,141),(142,143),(144,147),(145,146)]:
        h,k=[unpack(i,'history','steps').astype(float) for i in [n,m]]
        rows=[]
        for j,(a,b) in enumerate(zip(h,k,strict=True)):
            row=[norm(b[0])/norm(a[0]),cos(a[0].ravel(),b[0].ravel()),norm(a[1]-b[1])/norm(a[1]),norm(a[2]-b[2])]
            emit('update',step=j,arms=[n,m],values=row);rows.append(row)
        diff=[]
        for p,q in zip(events(n,'targets'),events(m,'targets'),strict=True):
            assert p['slots']==q['slots'] and p['labels']==q['labels'] and p['index']==q['index']
            diff.extend(abs(np.subtract(p['target'],q['target'])))
        x,y=[np.concatenate([unpack(i,'pred'+str(j)) for j in range(4,8)]) for i in [n,m]]
        counts=[]
        for j,(a,b) in enumerate(zip(x,y)):
            l,r=({tuple(t[1:]):float(t[0]) for t in z} for z in [a,b]);common=l.keys()&r.keys()
            flips=0
            for c in {v[0] for v in common}:
                sub=[v for v in common if v[0]==c]
                p,q=[np.array([w[v] for v in sub]) for w in [l,r]]
                flips+=int(np.sum(((p[:,None]-p)*(q[:,None]-q))<0))//2
            counts.append([300-len(l),300-len(r),len(common),len(l)-len(common),flips])
        emit('ranking',arms=[n,m],counts=counts)
        res[str(n)]=dict(targetMAE=np.mean(diff),mean= np.mean(rows,0),maxClipRel=np.max(rows,0)[2],endDistance=rows[-1][-1],rank=total(counts))
    return res
def L13():
    rows=[]
    for e in events(104,'auxgrad'):
        p,q=(np.array(e[k]) for k in ['primary','secondary'])
        row=[cos(p,q),cos(p[:92],q[:92]),cos(p[92:],q[92:]),p[:91]@q[:91],p[91]*q[91],p[92:]@q[92:]]
        rows.append(row);emit('components',step=e['step'],values=row)
    z=[unpack(n,'probe') for n in [176,177]]
    return dict(mean=np.mean(rows,0),positive=(np.asarray(rows)>0).sum(0),dualIdentical=np.array_equal(unpack(104,'states','steps'),unpack(105,'states','steps')),mass=compare(z,[summary(n)['hits'] for n in [176,177]]))
def L14():
    masks=[]
    for x,y,e in zip(events(99,'hide'),events(100,'hide'),events(100,'pair'),strict=True):
        assert x['index']==y['index']==e['index'] and x['hidden']==y['hidden']
        nums=[len(y['hidden']),len(set(np.where(y['ignored_candidates'])[0])-set(e['match']))]
        masks.append(nums);emit('ignored',image=e['index'],counts=nums)
    r={'hidden':total(masks),'negative':compare([unpack(n,'probe') for n in [97,99,100]],[summary(n)['hits'] for n in [97,99,100]])}
    for step in (0,5,11,21,32):
        zs=[unpack(n,'probe'+str(step))[:32] for n in (96,136,134,135)]
        emit('checkpoint',step=step)
        r[str(step)]=compare(zs)
        r[str(step)]['classFlip']=[np.sum(x[:,:,1]!=zs[0][:,:,1]) for x in zs[1:]]
    return r
def L15():
    def budget(n):
        rows=[]
        for e in events(n,'teacher'):
            v=np.array([sum(t[2]==c and t[3] for t in e['items']) for c in range(3)])
            assert [sum(e['items'][i][2]==c for i in e['chosen']) for c in range(3)]==list(v)
            rows.append(v)
        return np.array(rows)
    a,b=budget(111),budget(113)
    for n in (158,159,160):
        v=np.zeros_like(a)
        for e in events(n,'quota_match'):
            v[e['step'],e['area']]=len(e['selected'])
            assert e['count']==len(e['selected'])
        assert np.array_equal(a,v)
    emit('quota',preferred=a,originalRandom=b)
    arms=[107,109,111,113,158,159,160]
    return dict(preferred=a.sum(),original=b.sum(),differentCells=np.sum(a!=b),
        last=compare([unpack(n,'probe') for n in arms],[summary(n)['hits'] for n in arms]),
        third=compare([unpack(n,'probe','third') for n in arms]))
def L16():
    h=[unpack(n,'history','states').astype(float)[:,0] for n in [150,151,153,152]]
    rows=[]
    for j,(a,b,c,d) in enumerate(zip(*h,strict=True)):
        row=[cos(b-a,c-a),norm(d-b-c+a),*[norm(x) for x in [a,b,c,d]]]
        rows.append(row);emit('interaction',step=j,stats=row)
    return dict(initial=rows[0],clip=(np.array(rows)[:,2:]>.1).sum(0),meanNorm=np.mean(rows,0)[2:])
def L17():
    r={}
    for rule in ['cut2','cut4','cut6']:
        stats=[]
        for x,y in zip(events(119,rule+'Mix'),events(119,rule+'Score'),strict=True):
            assert x['n']==y['n'] and x['small']==y['small']
            groups=[set(np.where(x['small'])[0]),set(np.where(~np.array(x['small'],bool))[0])]
            row=[[len(g),len(g&set(x['matched'])),len(g&set(y['matched']))] for g in groups]
            stats.append(row)
        emit('teacher',rule=rule,byImage=stats);r[rule]=total(stats)
    pred=np.concatenate([unpack(95,'val'+str(j)) for j in [0,1]])
    ref=unpack(92,'orig')
    agree=[]
    for i,e in enumerate(events(119,'match')):
        k=events(119,'selected')[i]['indices'];q=pred[i,:100,1]==ref[i,e['assignment'],1]
        agree.append([len(k),q[k].sum(),q.sum()])
    emit('agreement',counts=agree);r['agree']=total(agree)
    dropped=[]
    for i,(x,y) in enumerate(paired(events(95,'eval')[:64],events(110,'eval'))):
        z=pred[i];rank=Counter();ct=[]
        for j,c in enumerate(z[:,1]):
            rank[c]+=1
            if j>=100:ct.append(rank[c])
        row=[x['n'],x['hit']-y['hit'],sum(k<=10 for k in ct)]
        dropped.append(row);emit('cut',step=i,counts=row)
    v=np.array(dropped);assert v[:,1].sum()==8
    r['removed']=dict(high=v[v[:,0]>=10].sum(0),low=v[v[:,0]<10].sum(0),images=int(sum(v[:,1]>0)),total=len(v)*200)
    return r
def L18():
    arms=range(167,172);zs=[unpack(n,'pred') for n in arms];res=compare(zs,[summary(n)['hits'] for n in arms])
    for i,n in enumerate(range(168,172),1):
        err=np.array([e['relative'] for e in events(n,'weight')]);mx=np.array([e['maxError'] for e in events(n,'prediction')])
        diff=np.subtract([e['hit'] for e in events(n,'eval')],[e['hit'] for e in events(167,'eval')])
        flip=np.sum(zs[0][:,:,1]!=zs[i][:,:,1],1)
        emit('round',arm=n,weight=err,maxError=mx,delta=diff,flip=flip)
        v=rng.integers(0,len(diff),(2000,len(diff)),dtype=np.uint8)
        sums=diff[v].sum(1);dump(str(n),hit_delta=sums)
        res[str(n)]=dict(medianWeight=np.median(err),medianOutput=np.median(mx),flips=sum(flip),deltaCI=ci(sums))
    return res
def L19():
    r={}
    for n in (6,7):
        for e in events(n,'cells'):
            seq=list(map(lambda x:Decimal(str(x)),e['values']))
            v=[b-a for a,b in zip(seq[::2],seq[1::2],strict=True)]
            if len(v)>1 and not e['row'].startswith('S06'):v.append(v[1]-v[0])
            assert v==list(map(Decimal,e['deltas']))
            emit('recalculate',name=e['row'],values=e['values'],result=list(map(str,v)))
            r[e['row']]=list(map(str,v))
    return r

def geo(b,g):
    def corners(x): return np.c_[x[:,:2]-x[:,2:]/2,x[:,:2]+x[:,2:]/2]
    x,y=corners(b),corners(g)
    io=ious(x,y)
    enc=(np.maximum(x[:,None,2:],y[:,2:])-np.minimum(x[:,None,:2],y[:,:2])).prod(-1)
    union=(b[:,None,2:].prod(-1)+g[:,2:].prod(-1))/(1+io)
    return 5*np.abs(b[:,None]-g).sum(-1)-2*(io-1+union/np.maximum(1e-15,enc)),io
def truth(r,ann):
    y=np.array([a['category_id'] for a in ann],int)
    t=np.array([a['bbox'] for a in ann]).astype(float).reshape(-1,4)/([r['width'],r['height']]*2)
    g=np.c_[t[:,:2]+t[:,2:]/2,t[:,2:]]
    return y,g,np.array([int(a['area']>=1024)+int(a['area']>=9216) for a in ann],int)
def train():
    z=np.concatenate([np.load(f) for n in (51,55) for f in sorted(folder(n).glob('output-*.npy'))])[:128].astype(float)
    ids=events(51,'frozen')+events(55,'frozen')
    for i,(r,ann) in enumerate(ground(True)):
        assert ids[i]['image']==r['id'] and ids[i]['step']==i
        y,g,sz=truth(r,ann)
        p=softmax(z[i,:,:92],1);b=z[i,:,92:]
        cost,io=geo(b,g)
        yield i,y,g,sz,p,b,cost,io
def solve(c): return linear_sum_assignment(c.T)[1]
def same(io,p,y):
    c=p[:,:91].argmax(1);ok=(c[:,None]==y)&(io>=.5)
    k=solve(-(101+io)*ok);j=np.flatnonzero(ok[k,np.arange(len(k))])
    return j,k[j]
def L20():
    cats=json.loads((folder(48)/'subset.json').read_bytes())['categories']
    freq=Counter(a['category_id'] for r,ann in ground(True) for a in ann)
    ids=np.array(sorted([x['id'] for x in cats],key=lambda k:(freq[k],k)))
    mapping=-np.arange(1,92)
    for v in cats:mapping[v['id']]=next(x['id'] for x in cats if x['supercategory']==v['supercategory'])
    maps=np.tile(mapping,(1001,1))
    for group in np.array_split(ids,4):maps[1:,group]=rng.permuted(maps[1:,group],axis=1)
    values=[];original=[]
    for i,y,g,sz,p,b,cost,io in train():
        cls=p[:,:91].argmax(1);j,k=np.where(io>=.5)
        def hits(c):return int(c[solve(-c),np.arange(len(y))].sum())
        flags=maps[:,cls[j]]==maps[:,y[k]]
        unique,ind=np.unique(flags,axis=0,return_inverse=True)
        pool=[]
        for f in unique:
            t=np.zeros(io.shape,int);t[j,k]=f;pool.append(hits(t))
        u=np.array(pool)[ind.ravel()]
        v=[len(same(io,p,y)[0]),int(u[0]),hits((io>=.5).astype(int))]
        original.append(v);values.append(u);emit('classes',step=i,counts=v,patterns=len(unique))
    t=total(values);dump('permuted',maps=maps.astype('i2'),counts=np.asarray(values,dtype='i2'))
    return dict(observed=total(original),randomMean=np.mean(t[1:]),ci=ci(t[1:]),tail=sum(t[1:]>=t[0]))
def L21():
    rows=[]
    for i,y,g,sz,p,b,cost,io in train():
        j,k=same(io,p,y)
        a=g[j];z=b[k]
        keep=np.all((a[:,:2]-.56*a[:,2:]>=0)&(a[:,:2]+.56*a[:,2:]<=1),axis=1)
        a=a[keep];z=z[keep]
        def calc(dx,f):
            w=a.copy();w[:,0]+=dx*w[:,2];w[:,2:]*=f
            return np.diag(geo(z,w)[1])
        m=np.stack([calc(-.05,1),calc(.05,1),calc(0,1.05),calc(0,1/1.05)],1)
        row=[len(z),*(m.sum(0)),*((m>=.75).sum(0))]
        rows.append(row);emit('interior',step=i,counts=row)
    sums=total(rows);v=np.array(rows)[rng.integers(0,128,(2000,128))].sum(1)
    diff=(v[:,[1,3]]-v[:,[2,4]])/v[:,:1];dump('mean_delta',draws=diff)
    return dict(raw=sums,mean=sums[1:5]/sums[0],leftMinusRight_growMinusShrink=np.quantile(diff,[.025,.975],axis=0))
def L22():
    items=list(train());std=[[],[]];records=[]
    for i,y,g,sz,p,b,cost,io in items:
        q=p[:,y];std[i//64].extend(np.stack([q.std(0),np.log(q).std(0)],1))
    scale=[np.median(x,0)[1]/np.median(x,0)[0] for x in std]
    for i,y,g,sz,p,b,cost,io in items:
        q=p[:,y];k=solve(cost-q);l=solve(cost-np.log(q));m=solve(cost-scale[1-i//64]*q)
        rows=np.stack([q[k,np.arange(len(k))],k!=l,k!=m,(k!=l)&(l==m),sz==0],1)
        records.extend(rows);emit('assign',step=i,count=len(y),baseline=k,log=l,scaled=m)
    a=np.array(records);return dict(scale=scale,targets=len(a),all=a.sum(0)[1:],low=a[a[:,0]<.1].sum(0)[1:],high=a[a[:,0]>=.1].sum(0)[1:])
def L23():
    grad=[];regs=[];nn=[]
    for i,y,g,sz,p,b,cost,io in train():
        k=solve(cost-p[:,y]);n=len(k);j=np.arange(n)
        reject=io[k,j]<.3
        random=np.zeros(n,bool)
        for c in range(3):
            ids=j[sz==c];random[rng.choice(ids,int(reject[ids].sum()),replace=False)]=True
        pos=p[k]-np.eye(92)[y]
        bg=.1*(p-np.eye(92)[91])
        other=bg.sum(0)-bg[k].sum(0)
        def reg(delta):return np.diag(geo(expit(logit(b[k])+delta),g)[0])
        eps=1.e-6
        db=np.array([(reg(d)-reg(-d))/(2*eps) for d in eps*np.eye(4)]).T
        def arm(r,negative,change):
            m=n-r.sum() if change else n
            return np.r_[(other+pos[~r].sum(0)+negative*bg[k[r]].sum(0))/(10+.9*m),db[~r].sum(0)/max(m,1)]
        a=np.stack([arm(np.zeros(n,bool),0,False),arm(reject,0,False),arm(reject,1,False),arm(reject,1,True),arm(random,0,False)])
        grad.append(a);regs.append(db.sum(0));nn.append(n)
        emit('masks',step=i,removed=j[reject],matchedRandom=j[random],small=int((reject&(sz==0)).sum()),n=n)
    order=rng.permutation(128).reshape(32,4);parts=[];angles=[]
    for step,ix in enumerate(order):
        batch=np.array(grad)[ix].mean(0);d=np.diff(batch[:4],axis=0)
        dr=batch[3]-batch[0];v=norm(dr)
        reg0=batch[0,92:];reg1=total(np.array(regs)[ix])/max(1,sum(np.array(nn)[ix]))
        angles.append(cos(reg0,reg1))
        row=[*np.linalg.norm(d,axis=1),norm(batch[4]-batch[0]),norm(batch[4]-batch[1])]
        if v>0:parts.append([*row,*(d@dr/v**2)])
        emit('steps',step=step,indices=ix,norms=row,regCosine=angles[-1])
    dump('gradient',byImage=grad,order=order)
    return dict(active=len(parts),wins=np.bincount(np.argmax(np.asarray(parts)[:,:3],1),minlength=3),median=np.median(parts,0),angle=np.quantile(angles,[.25,.5,.75]))
def L24():
    h=np.concatenate([np.load(f) for f in sorted(folder(68).glob('hidden-*.npy'))]).astype(float)
    raw=np.concatenate([np.load(f) for f in sorted(folder(68).glob('output-*.npy'))])
    data=[]
    for a,(r,ann) in zip(raw,ground(),strict=True):
        y,g,_=truth(r,ann);data.append((y,geo(a[:,92:].astype(float),g)[0]))
    table=np.empty((3,8,8))
    for u,n in enumerate((79,80,81)):
        for j in range(8):
            w=np.load(folder(n)/f'state-{j}.npy')[0].astype(float)
            a=h@w[:,:-1].T+w[:,-1];p=softmax(a,2)
            for l in range(8):
                num=den=loss=nt=0
                for i in range(16*l,16*l+16):
                    y,cost=data[i];k=solve(cost-p[i][:,y]);t=np.full(100,91);t[k]=y;v=np.where(t==91,.1,1)
                    num+=(-v*np.log(p[i,np.arange(100),t])).sum();den+=v.sum()
                    loss+=(cost[k,np.arange(len(k))]+2).sum();nt+=len(k)
                table[u,j,l]=num/den+loss/max(1,nt)
            emit('cross',arm=n,step=j,losses=table[u,j])
    err=max(abs(table[u,j,j]-row['after']) for u,n in enumerate((79,80,81)) for j,row in enumerate(summary(n)['rows']))
    assert err<1e-4,err
    d=table[1]-table[0];ix=np.array([r['changed']>0 for r in summary(79)['rows']])
    v=d[~np.eye(8,dtype=bool)].reshape(8,7)[ix]
    return dict(maxErr=err,meanByUpdate=v.mean(1),winsByUpdate=(v<0).sum(1),mean=v.mean())
def L25():
    z,t=[np.concatenate([unpack(94,'cache'+str(j),key) for j in range(4)]) for key in ('z','third')]
    direction=[];delta=[]
    for i,(r,ann) in enumerate(ground(True)):
        y=match(t[i],ann);x=match(z[i],ann);rows=[]
        for j in sorted(y.keys()&x.keys()):
            l,b,w,h=ann[j]['bbox'];g=np.array([l,b,l+w,b+h]);u=z[i,x[j],2:];v=t[i,y[j],2:]
            if ious(u[None],g[None])[0,0]<=ious(v[None],g[None])[0,0]:continue
            def cx(a):return np.r_[(a[:2]+a[2:])/2,a[2:]-a[:2]]/np.array([r['width'],r['height']]*2)
            a=cx(v);gain=a*(1-a)
            teacher=np.sign(cx(u)-a)*gain;target=np.sign(cx(g)-a)*gain
            val=cos(teacher,target)
            if val is not None:
                rows.append([j,val]);direction.append(val);delta.append(teacher)
        emit('teacher',step=i,cosines=rows)
    vec=np.array(delta)
    return dict(n=len(vec),negative=sum(v<0 for v in direction),median=np.median(direction),retained=norm(vec.sum(0))/np.linalg.norm(vec,axis=1).sum())
def L26():
    rows=[]
    for i,y,g,sz,p,b,cost,io in train():
        j,k=same(io,p,y);r,ann=groundData[i];wh=np.array([r['width'],r['height']])
        lengths=np.linalg.norm(g[:,2:]*wh,axis=1)
        d=np.linalg.norm((g[:,None,:2]-g[:,:2])*wh,axis=2)/np.maximum(lengths[:,None],lengths)
        near=((d<=1)&(y[:,None]==y)&~np.eye(len(y),dtype=bool)).any(1)
        rank=np.argsort(np.argsort(-p[:,:91].max(1),kind='stable'))
        base=solve(cost-p[:,y]);hidden=rng.choice(len(y),round(.1*len(y)),replace=False)
        keep=np.ones(len(y),bool);keep[hidden]=False;new=solve((cost-p[:,y])[:,keep])
        survive=np.isin(base[hidden],new)
        rec=[]
        for v,h in [(j,rank[k]>=50),(hidden,survive)]:
            for size in range(3):
                q=sz[v]==size
                if not (any(q&near[v]) and any(q&~near[v])):continue
                rec.append([int(v is hidden),int(size),int(sum(q&near[v])),int(sum(q&near[v]&h)),int(sum(q&~near[v])),int(sum(q&~near[v]&h))])
        rows.extend(rec);emit('conditional',step=i,records=rec)
    return {str(t):total([v[2:] for v in rows if v[0]==t]) if any(v[0]==t for v in rows) else None for t in [0,1]}
def L27():
    rows=[]
    for i,y,g,sz,p,b,cost,io in train():
        a=cost-p[:,y];k=solve(a)
        v,w=linear_sum_assignment(np.repeat(a,5,axis=1).T);z=v//5
        def grad(slot,tgt,wt):
            l=np.full(100,91);l[slot]=tgt;mask=np.full(100,.1);mask[slot]=wt
            return (p-np.eye(92)[l])*mask[:,None]/mask.sum()
        x=grad(k,y,1);u=grad(w,y[z],1/np.bincount(z,minlength=len(y))[z])
        p1=np.isin(np.arange(100),k);p2=np.isin(np.arange(100),w)
        row=[(x[m]*u[m]).sum() for m in [p1^p2,~(p1|p2),p1&p2]]+[(x*u).sum(),x.sum(0)@u.sum(0),int((p1^p2).sum())]
        emit('partition',step=i,counts=row);rows.append(row)
    v=np.array(rows)
    return dict(sums=v.sum(0),negative=(v<0).sum(0),conflictImages=sum(v[:,-1]>0))
if mode=='L26':groundData=ground(True)
emit('begin',protocol=mode,sources=plan['sources'])
import signal
signal.alarm(120)
result=globals()[mode]()
(out/'summary.json').open('x').write(json.dumps(native(result),allow_nan=False)+'\n')
emit('done',protocol=mode)
print(mode,json.dumps(native(result),allow_nan=False))
