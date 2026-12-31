"""Crowd-aware follow-ups. Build the evaluation API only with the D256 whitelist."""
from resolve_detail import *
import hashlib
import zipfile
from pycocotools.coco import COCO
from pycocotools.cocoeval import COCOeval


def source(name):
    with zipfile.ZipFile(plan['inputs']['archive']) as f:
        raw=f.read('annotations/instances_'+name+'2017.json')
    sha=hashlib.sha256(raw).hexdigest()
    if name=='val':
        assert sha=='e8c7f7908f1d7278341fae127d0da654f102f11bd7b21d8aeefa635b8c810b6f'
    emit('source',split=name,sha256=sha)
    return json.loads(raw)


def N27():
    data=source('val')
    ids={r['id'] for r,a in dev()}
    assert len(ids)==256
    ann=[{k:x[k] for k in ['image_id','id','category_id','bbox','iscrowd','area']}
         for x in data['annotations'] if x['image_id'] in ids]
    ordinary={x['id']:x for x in ann if not x['iscrowd']}
    assert len(ordinary)==1861
    for i,(r,a) in enumerate(dev()):
        for t in a:
            x=ordinary[t['id']]
            assert x['image_id']==r['id'] and x['category_id']==t['category_id']
            assert np.allclose(x['bbox'],t['bbox'],atol=1e-5,rtol=0)
        emit('check',step=i,image=r['id'],count=len(a))
    obj=dict(images=[dict(id=r['id'],width=r['width'],height=r['height']) for r,_ in dev()],
             annotations=ann,categories=data['categories'],info={})
    (out/'development.json').open('x').write(json.dumps(obj))
    return dict(images=len(ids),ordinary=len(ordinary),crowd=len(ann)-len(ordinary))


def N28():
    freq=Counter(a['category_id'] for a in source('train')['annotations'] if not a['iscrowd'] and a['area']>0)
    classes=sorted({a['category_id'] for _,ann in dev() for a in ann})
    cut=np.median([freq[c] for c in classes])
    rows=[]
    emit('train',counts=freq,cut=cut)
    for i,z in enumerate(rt()):
        _,y,_=objects(i)
        base=set(pairs(z[:100],i))
        full=set(pairs(z,i))
        low={j for j,c in enumerate(y) if freq[c]<=cut}
        lost=full-base
        rows.append([len(full),len(lost),len(full&low),len(lost&low)])
        emit('lost',step=i,targets=[[j,y[j],freq[y[j]]] for j in sorted(lost)],counts=rows[-1])
    assert list(total(rows)[:2])==[397,8]
    b=boot(rows)
    b=b[b[:,1]>0]
    return dict(full_lost_low_lowLost=total(rows),valid=len(b),interval=ci(b[:,3]/b[:,1]-b[:,2]/b[:,0]))


def evaluate(tag,zs,ratio=1.,clip=True,area=True):
    gt=COCO(plan['inputs']['annotations'])
    records=[]
    for i,z in enumerate(zs):
        r=dev()[i][0]
        image=r['id']
        for a in gt.imgToAnns[image]:
            if ratio==1 or a['iscrowd']:continue
            x,y,w,h=a['bbox']
            dx,dy=w*(ratio-1)/2,h*(ratio-1)/2
            b=[x-dx,y-dy,x+w+dx,y+h+dy]
            if clip:b=np.clip(b,0,[r['width'],r['height']]*2)
            x,y,u,v=b
            a['bbox']=[x,y,u-x,v-y]
            if area:a['area']*=(u-x)*(v-y)/(w*h)
        for k in np.argsort(-z[:,0],kind='stable'):
            s,c,x,y,u,v=map(float,z[k])
            records.append(dict(image_id=image,category_id=int(c),score=s,bbox=[x,y,u-x,v-y]))
    ev=COCOeval(gt,gt.loadRes(records),'bbox')
    ev.params.imgIds=[r['id'] for r,_ in dev()[:len(zs)]]
    ev.evaluate()
    ev.accumulate()
    ev.summarize()
    dump(tag,precision=ev.eval['precision'],recall=ev.eval['recall'])
    emit('metrics',tag=tag,stats=ev.stats)
    return ev,100*ev.stats[:6]


def baseline():
    zs=[]
    for i,(r,_) in enumerate(dev()):
        a=layers(i)[-1]
        p=softmax(a[:,:92],1).astype(float)[:,:91]
        zs.append(np.c_[p.max(1),p.argmax(1),corners(a[:,92:].astype(float))*([r['width'],r['height']]*2)])
    ev,metrics=evaluate('base',zs)
    assert abs(metrics[0]-100*summary(14)['AP'])<.001
    return zs,ev


def N29():
    zs,_=baseline()
    result={}
    for key,r,c,a,n in [('origPlus',1.05,True,True,30),('origMinus',.95,True,True,31),
                        ('fixedPlus',1.05,True,False,0),('fixedMinus',1/1.05,True,False,0),
                        ('openPlus',1.05,False,False,0),('openMinus',1/1.05,False,False,0)]:
        _,result[key]=evaluate(key,zs,r,c,a)
        if n:assert abs(result[key][0]-100*summary(n)['AP'])<.001
    return result


def N30():
    zs,ev=baseline()
    lookup={i+1:x['image_id'] for i,x in enumerate(ev.cocoDt.dataset['annotations'])}
    tp=set()
    for d in ev.evalImgs:
        if not d or d['aRng']!=ev.params.areaRng[0]:continue
        for j,k in enumerate(d['dtIds']):
            if d['dtMatches'][0,j] and not d['dtIgnore'][0,j]:tp.add(k)
    arms=defaultdict(list)
    for i,z in enumerate(zs):
        keep=set(events(16)[i]['kept_slots'])
        rank=np.argsort(np.argsort(-z[:,0],kind='stable'))
        hit={j for j,t in enumerate(rank) if int(i*100+t+1) in tp}
        assert lookup[i*100+1]==dev()[i][0]['id']
        gone=set(range(100))-keep
        emit('suppressed',step=i,tp=sorted(hit&gone),other=sorted(gone-hit))
        for name,drop in [('tp',gone&hit),('other',gone-hit),('all',gone)]:
            arms[name].append(z[[j for j in range(100) if j not in drop]])
    result={k:evaluate(k,v)[1] for k,v in arms.items()}
    assert abs(result['all'][0]-100*summary(16)['AP'])<.001
    return dict(base=100*ev.stats[:6],arms=result)


def weighted(ev,weights):
    # Per-threshold ignores vary with crowd overlap. Group identical resampled detections.
    order={r['id']:j for j,(r,a) in enumerate(dev())}
    values=np.zeros(len(weights))
    den=np.zeros(len(weights))
    for cat in ev.params.catIds:
        rows=[d for d in ev.evalImgs if d and d['category_id']==cat and d['aRng']==ev.params.areaRng[0]]
        if not rows:continue
        labels=np.zeros(64)
        for d in rows:labels[order[d['image_id']]]=(d['gtIgnore']==0).sum()
        if not labels.sum():continue
        counts=weights@labels
        den+=counts>0
        scores=np.concatenate([d['dtScores'] for d in rows])
        ix=np.argsort(-scores,kind='stable')
        ids=np.concatenate([np.full(len(d['dtIds']),order[d['image_id']],int) for d in rows])[ix]
        good=np.concatenate([~d['dtIgnore'] for d in rows],1)[:,ix]
        hit=np.concatenate([d['dtMatches']>0 for d in rows],1)[:,ix]&good
        for mask,correct in zip(good,hit):
            j=np.flatnonzero(correct)
            if not len(j):continue
            for start in range(0,len(weights),100):
                s=slice(start,start+100)
                w=weights[s][:,ids]
                rank=np.cumsum(w*mask,1)[:,j]
                tp=np.cumsum(w[:,j],1)
                pr=np.maximum.accumulate((tp/np.maximum(rank,1))[:,::-1],1)[:,::-1]
                bins=np.searchsorted(np.linspace(0,1,101),tp/np.maximum(counts[s,None],1),side='right')
                values[s]+=(np.diff(bins,axis=1,prepend=0)*pr).sum(1)/1010
    return 100*values/den


def N31():
    data,_=budgets()
    w=np.vstack([np.ones(64,int),rng.multinomial(64,np.full(64,1/64),5000)])
    metrics={}
    scores=[]
    for name in ['top50','topD','distinct50','distinctD']:
        e,stats=evaluate(name,data[name])
        y=weighted(e,w)
        assert abs(stats[0]-y[0])<1e-6,(name,stats[0],y[0])
        metrics[name]=stats
        scores.append(y)
    a,b,c,d=scores
    delta=a-b-c+d
    dump('paired',counts=w,ap=scores,delta=delta)
    return dict(metrics=metrics,interaction=delta[0],interval=ci(delta[1:]),nonpositive=sum(delta[1:]<=0))


def N32():
    from PIL import Image
    import torch,argparse
    from main import get_args_parser
    from models import build_model,backbone
    from datasets.coco import make_coco_transforms
    torch.set_num_threads(4 if mode=="N32R" else 1)
    torch.manual_seed(42)
    backbone.is_main_process=lambda:False
    net=build_model(get_args_parser().parse_args(['--device','cpu']))[0]
    with torch.serialization.safe_globals([argparse.Namespace]):
        net.load_state_dict(torch.load(plan['inputs']['weights'],map_location='cpu',weights_only=True)['model'])
    net.eval().requires_grad_(False)
    prep=make_coco_transforms('val')
    rows=[]
    for i,(r,_) in enumerate(dev()[:32]):
        x,_=prep(Image.open(Path(plan['inputs']['images'])/r['file_name']).convert('RGB'),None)
        b=objects(i)[0]/([r['width'],r['height']]*2)
        choices=[]
        for left in [0,4/9]:
            for top in [0,4/9]:
                ids=set(np.flatnonzero(((b[:,:2]>=[left,top])&(b[:,2:]<=[left+5/9,top+5/9])).all(1)))
                choices.append((len(ids),left,top,ids))
        _,l,t,inside=max(choices,key=lambda c:c[0])
        h,w=x.shape[-2:]
        crop=torch.zeros_like(x)
        a=slice(int(h*t),int(np.ceil(h*(t+5/9))))
        c=slice(int(w*l),int(np.ceil(w*(l+5/9))))
        crop[:,a,c]=x[:,a,c]
        v=[]
        for arm,u in [('full',x),('mask',crop)]:
            if mode!='N32R' or i<2 or arm!='full':
                with torch.inference_mode():
                    pred=net([u])
                    z=dec(torch.cat([pred['pred_logits'][0],pred['pred_boxes'][0]],1).numpy(),r)
                if arm=='full':assert np.array_equal(z[:,1],dec(layers(i)[-1],r)[:,1])
            if mode=='N32R' and arm=='full':z=dec(layers(i)[-1],r)
            v.append([len(inside&set(pairs(z,i,s))) for s in [.5,.75]])
            emit('context',step=i,arm=arm,box=[l,t],ids=sorted(inside),prediction=z,counts=v[-1])
        rows.append([len(inside),*v[0],*v[1]])
    a=boot(rows)
    return [total(rows),ci(a[:,3]-a[:,1]),ci(a[:,4]-a[:,2])]


def label(b,c,s,anns):
 target=np.zeros(len(b));valid=np.ones(len(b),bool)
 box=np.array([a['bbox'] for a in anns],float).reshape(-1,4);box[:,2:]+=box[:,:2]
 cl=np.array([a['category_id'] for a in anns]);crowd=np.array([bool(a['iscrowd']) for a in anns],bool)
 inter=np.maximum(0,np.minimum(b[:,None,2:],box[:,2:])-np.maximum(b[:,None,:2],box[:,:2])).prod(2)
 a=(b[:,2:]-b[:,:2]).prod(1)[:,None]
 ov=inter/np.maximum(1e-18,np.where(crowd,a,a+(box[:,2:]-box[:,:2]).prod(1)-inter))
 used=set()
 for k in np.argsort(-s,kind='stable'):
  ok=(ov[k]>=.5)&(cl==c[k]);reg=np.flatnonzero(ok&~crowd)
  avail=[j for j in reg if j not in used]
  if avail:used.add(max(avail,key=lambda j:ov[k,j]));target[k]=1
  elif not len(reg) and np.any(ok&crowd):valid[k]=False
 return target,valid
def N33():
    gt=COCO(plan['inputs']['annotations'])
    threshold=summary(76)['threshold']
    sample=np.concatenate([np.load(folder(69)/f'samples-{i}.npy') for i in range(0,640,160)])[512:]
    a=[]
    for ((r,ann),x) in zip(ground(),sample,strict=True):
        neg=(x[:,1]==0)&(x[:,2]==1)
        a.append([len(ann),sum(neg),sum(neg&(x[:,0]>threshold))])
    assert total(a)[2]==64
    b=[]
    for i,(r,ann) in enumerate(dev()):
        z=dec(layers(i)[-1],r)
        y,valid=label(z[:,2:],z[:,1],z[:,0],gt.imgToAnns[r['id']])
        n=(y==0)&valid
        b.append([len(ann),sum(n),sum(n&(z[:,0]>threshold))])
        emit('tail',step=i,negative=n,counts=b[-1])
    def sample_rate(rows):
        counts,neg,fp=np.array(rows).T
        group=np.digitize(counts,[4,10])
        ix=np.r_[np.arange(len(rows))[None],rng.integers(len(rows),size=(2000,len(rows)))]
        w=np.array([(group[ix]==j).mean(1) for j in range(3)]).T
        f=np.array([((group[ix]==j)*fp[ix]).mean(1) for j in range(3)]).T
        return w,f/np.maximum(w,1e-10)
    w,r=sample_rate(a)
    v,t=sample_rate(b)
    delta=np.column_stack([(v*t-w*r).sum(1),(w*(t-r)).sum(1),(v*(t-r)).sum(1)])
    dump('sample',a=a,b=b,w=w,v=v,r=r,t=t,delta=delta)
    return dict(probe=total(a),dev=total(b),raw_adjustFirst_adjustLast=delta[0],interval=np.quantile(delta[1:],[.025,.975],axis=0))


def N41():
    freq=Counter(a['category_id'] for a in source('train')['annotations'] if not a['iscrowd'] and a['area']>0)
    cut=np.median([freq[c] for c in sorted({a['category_id'] for _,ann in dev() for a in ann})])
    labels=json.load(open(plan['inputs']['subset']))
    images=labels['images'][:128]+labels['images'][512:]
    assert [e['image'] for e in events(95,'rt') if e['group']=='train']==[r['id'] for r in images]
    assert not {r['id'] for r in images}&{r['id'] for r,_ in dev()}
    zs=np.concatenate([unpack(95,'train'+str(i)) for i in range(8)])
    assert zs.shape==(256,300,6)
    rows=[]
    for i,(r,z) in enumerate(zip(images,zs)):
        ann=[a for a in labels['annotations'] if a['image_id']==r['id'] and not a['iscrowd'] and a['area']>0]
        y=np.array([a['category_id'] for a in ann])
        b=np.array([a['bbox'] for a in ann],float).reshape(-1,4)
        b[:,2:]+=b[:,:2]
        def hit(v):
            io=ious(v[:,2:],b)
            ok=(io>=.5)&(v[:,1,None]==y)
            k,j=linear_sum_assignment(-((101+io)*ok))
            return set(j[ok[k,j]].tolist())
        first=list(np.unique(z[:,1],return_index=True)[1])
        idx=sorted((first+[k for k in range(len(z)) if k not in first])[:100])
        full,base,new=map(hit,[z,z[:100],z[idx]])
        tail={k for k,c in enumerate(y) if freq[c]<=cut}
        lost=full-base
        rows.append([len(full),len(full&tail),len(lost),len(lost&tail),len(base),len(new),len(new&tail)-len(base&tail),int(bool(lost))])
        emit('allocation',step=i,image=r['id'],full=sorted(full),base=sorted(base),new=sorted(new),indices=idx,tail=sorted(tail),counts=rows[-1])
    b=boot(rows)
    b=b[b[:,2]>0]
    return dict(cut=cut,T=total(rows[:128]),P=total(rows[128:]),all=total(rows),share=ci(b[:,3]/b[:,2]-b[:,1]/b[:,0]),net=ci(b[:,5]-b[:,4]),tailNet=ci(b[:,6]))


if __name__=='__main__':
    run(globals()[mode.rstrip('R')])
