from screen import *
from util.box_ops import generalized_box_iou as giou,box_cxcywh_to_xyxy as xy,box_xyxy_to_cxcywh as cx
import torch.nn.functional as F
torch.set_num_threads(1)
gt=COCO(str(P['subset']));rows=gt.dataset['images'][:128]+gt.dataset['images'][512:]
rng=np.random.default_rng(cfg['seed']);order=rng.permutation(128);hider=np.random.default_rng(42)
def load(i):
 r=rows[i];a=[x for x in gt.imgToAnns[r['id']] if not x['iscrowd'] and x['area']>0]
 y=torch.tensor([x['category_id'] for x in a],dtype=torch.long)
 g=cx((box_convert(torch.tensor([x['bbox'] for x in a]).float().reshape(-1,4),'xywh','xyxy')/torch.tensor([r['width'],r['height']]*2)).clamp(0,1))
 if cfg['protocol']=='N40':
  if i<32:return None
  im=Image.open(P['pics']/r['file_name']).convert('RGB')
  assert im.size==(r['width'],r['height'])
  result=network([prep(im)])
  a,b=result['pred_logits'],result['pred_boxes']
  x=states[-1][-1,0]
  pack('image'+str(i),a=a,b=b,h=x)
  emit('feature',step=i,image=r['id'],shape=list(x.shape))
  return a,b,g,y,x
 t=np.load(P['features']/f'{i}.npz')
 return torch.tensor(t['a']),torch.tensor(t['b']),g,y
if cfg['protocol']=='N40':
 import signal
 signal.alarm(900)
 torch.set_num_threads(4)
 network=model()
 states=[None]
 def record(mod,args,res):states[0]=args[0]
 network.class_embed.register_forward_hook(record)
data=[load(i) for i in range(256)]
def match(l,b,g,y):
 cost=5*torch.cdist(b,g,p=1)-2*giou(xy(b),xy(g))-l.softmax(1)[:,y]
 t,k=linear_sum_assignment(cost.detach().T.numpy())
 assert len(t)==len(y)
 return torch.tensor(k),cost.detach()
def ious(b,g):return box_iou(xy(b),xy(g))
def ce(l,k,y,weights=None,ignore=None):
 t=torch.full((len(l),),91);t[k]=y
 w=torch.full((len(l),),.1);w[k]=1 if weights is None else weights
 if ignore is not None:w[ignore&(t==91)]=0
 return (F.cross_entropy(l,t,reduction='none')*w).sum()/w.sum()
def reg(b,k,g):return 5*F.l1_loss(b[k],g,reduction='none').sum(1).mean()+2*(1-giou(xy(b[k]),xy(g)).diag().mean()) if len(g) else b.sum()*0
def apply(a,b,v):return a+v[:92],(torch.logit(b.clamp(1.e-7,1-1.e-7))+v[92:]).sigmoid()
key=cfg['protocol']
rng=np.random.default_rng(cfg['seed'])


def cache(i):
    return np.load(P['features']/f'{i}.npz')


def finish(zs,tag='probe'):
    pack(tag,z=torch.stack(zs))
    return evaluate(rows[128:128+len(zs)],zs,gt)


def probe(v):
    zs=[]
    for i in range(128,256):
        a,b,_,_=data[i]
        l,b=apply(a[-1],b[-1],v.detach())
        zs.append(decode(l,b,torch.tensor([rows[i]['width'],rows[i]['height']]*2)))
    return finish(zs)


def interval(x):
    x=np.asarray(x)
    sample=rng.integers(0,len(x),size=(2000,len(x)))
    pack('resamples',sample=sample,values=x)
    return np.quantile(x[sample].mean(1),[.025,.975],axis=0).tolist()


def alt():
    base=[]
    second=[]
    for i,row in enumerate(data):
        if row is None:
            base.append(None)
            second.append(None)
            continue
        a,b,g,y=row[:4]
        k,c=match(a[-1],b[-1],g,y)
        x=row[4] if key=='N40' else torch.tensor(cache(i)['h'][-1])
        def gradient(t):
            lab=torch.full((100,),91)
            lab[t]=y
            w=torch.where(lab==91,.1,1.)
            d=(a[-1].softmax(1)-F.one_hot(lab,92))*w[:,None]
            return (d.T@torch.column_stack([x,torch.ones(100)])).flatten()
        base.append(gradient(k))
        if i>=128:continue
        idx=torch.arange(len(k))
        best=None
        for j,s in enumerate(k):
            costs=c.clone()
            costs[s,j]=torch.inf
            cand=torch.tensor(linear_sum_assignment(costs.T.numpy())[1])
            gap=float((c[cand,idx]-c[k,idx]).sum())
            if best is None or gap<best[0]:best=(gap,cand)
        t=best[1] if best and best[0]/int((best[1]!=k).sum())<=.13517 else k
        second.append(gradient(t))
        emit('candidate',step=i,k=k,t=t)
    target=torch.stack(base[128:]).sum(0)
    delta=[]
    for i in range(32,128,4):
        a,b=[torch.stack(r[i:i+4]).sum(0) for r in (base,second)]
        if torch.equal(a,b):continue
        if key=='N40':
            diff=[float(F.cosine_similarity(b[s],target[s],dim=0)-F.cosine_similarity(a[s],target[s],dim=0)) for s in (slice(None),slice(256,None,257))]
            emit('batch',step=i,delta=diff)
            delta.append(diff)
        else:
            delta.append(float(F.cosine_similarity(b,target,dim=0)-F.cosine_similarity(a,target,dim=0)))
    if key=='N40':
        return dict(active=len(delta),mean=np.mean(delta,axis=0).tolist(),interval=interval(delta))
    return dict(active=len(delta),mean=float(np.mean(delta)),interval=interval(delta))


def teach():
    effects=[]
    for n in [111,158,159,160]:
        d=P['r'+str(n)]
        events=[e for f in sorted(d.glob('events-*.jsonl')) for e in map(json.loads,f.open())]
        pairs={e['index']:e['match'] for e in events if e['phase']=='pair'}
        state=torch.tensor(unpack(d/'states')['steps'][:,2])
        batches=[]
        taken=0
        for e in (t for t in events if t['phase']=='teacher'):
            j=e['step']
            v=state[j-1] if j else torch.zeros(96)
            raw=[]
            for i in order[j*4:j*4+4]:
                a,b,g,y=data[i]
                l,b=apply(a,b,v)
                t=match(l[0],b[0],g,y)[0]
                s=match(l[1],b[1],g,y)[0]
                assert s.tolist()==pairs[i]
                for h in range(len(g)):
                    assert [int(i),h]==e['items'][len(raw)][:2]
                    raw.append((b[0,t[h]],b[1,s[h]],g[h]))
                emit('assignment',arm=n,step=j,index=int(i),early=t,late=s)
            ids=e['chosen']
            taken+=len(ids)
            if not ids:
                batches.append([0.,0.])
                continue
            x,z,g=torch.stack([torch.stack(raw[h]) for h in ids]).unbind(1)
            direction=(z-x).sign()*x*(1-x)
            def diff(d):
                y=(torch.logit(x.clamp(1e-7,1-1e-7))+.003*F.normalize(d,dim=-1)).sigmoid()
                return float((y-g).abs().sum()-(x-g).abs().sum())
            batches.append([diff(direction),diff(direction.sum(0))])
            emit('direction',arm=n,step=j,selected=ids,delta=batches[-1])
        assert taken==478
        effects.append(batches)
    d=np.array(effects[0])-np.mean(effects[1:],0)
    return dict(totals=np.sum(effects,1).tolist(),interval=interval(d))


def control():
    v=torch.zeros(96,requires_grad=True)
    opt=torch.optim.AdamW([v],lr=.003,weight_decay=.0001)
    history=[]
    seen=count=0
    for step,batch in enumerate(order.reshape(32,4)):
        loss=[]
        opt.zero_grad()
        for i in batch:
            a,b,g,y=data[i]
            l,b=apply(a[-1],b[-1],v)
            k,_=match(l,b,g,y)
            n=len(y)
            if key.startswith('N23'):
                num=round((seen+n)*.1)-round(seen*.1)
                seen+=n
                hide=rng.choice(n,num,replace=False)
                count+=num
                visible=torch.ones(n,dtype=torch.bool)
                visible[hide]=False
                ig=None
                if mode in ('ignore','missing'):
                    if mode=='ignore':ig=(ious(b.detach(),g[~visible])>=.5).any(1)
                    g,y=g[visible],y[visible]
                    k,_=match(l,b,g,y)
                obj=ce(l,k,y,ignore=ig)+reg(b,k,g)
                if mode=='soft':
                    mass=1-num/max(1,n)
                    lab=torch.full((100,),91)
                    lab[k]=y
                    w=torch.full((100,),.1)
                    w[k]=mass
                    obj=(F.cross_entropy(l,lab,reduction='none')*w).sum()/(10+.9*n)+mass*reg(b,k,g)
                emit('mask',step=step,index=int(i),nominal=hide,match=k)
            else:
                ok=ious(b,g)[k,torch.arange(n)].detach()>=.3
                if mode=='base':ok[:]=True
                count+=int((~ok).sum())
                lab=torch.full((100,),91)
                lab[k[ok]]=y[ok]
                w=torch.full((100,),.1)
                w[k[ok]]=1
                if mode in ['ignore','denom']:w[k[~ok]]=0
                fixed=mode in ['ignore','background']
                den=(10+.9*n) if fixed else w.sum()
                obj=(F.cross_entropy(l,lab,reduction='none')*w/den).sum()+reg(b,k[ok],g[ok])*(float(ok.sum())/max(1,n) if fixed else 1.)
                emit('accepted',step=step,index=int(i),match=k,valid=ok)
            loss.append(obj)
        total=torch.stack(loss).mean()
        total.backward()
        grad=v.grad.clone()
        norm=torch.nn.utils.clip_grad_norm_([v],.1,error_if_nonfinite=True)
        opt.step()
        history.append(torch.stack([grad,v.grad,v.detach(),opt.state[v]['exp_avg'],opt.state[v]['exp_avg_sq']]))
        emit('step',step=step,norm=float(norm),loss=float(total.detach()))
    pack('states',steps=torch.stack(history))
    res=probe(v)
    if mode in ['k1','orig']:
        ref=json.load(open(P['ref']/'summary.json'))
        assert all(abs(res[x]-ref[x])<.001 for x in ('AP','APS')),(res,ref)
    return dict(metrics=res,quota=count)


def features():
    net=model()
    tr=net.transformer
    q=net.query_embed.weight[:,None]
    fit=mode.startswith('adapt')
    if fit:
        inputs=[]
        targets=[]
        for i in range(128):
            a=cache(i)
            x=torch.tensor(a['c5'])[:,0]
            inputs.append(x+x.mean(0) if mode=='adaptMean' else x)
            targets.append(torch.tensor(a['mem'])[:,0])
        x,y=torch.cat(inputs),torch.cat(targets)
        mu=x.mean(0)
        center=y.mean(0)
        x=x-mu
        gram=x.T@x
        beta=torch.linalg.solve(gram+.01*gram.diag().mean()*torch.eye(256),x.T@(y-center))
        pack('ridge',beta=beta,mu=mu,center=center)
    v=torch.zeros(355,requires_grad=True)
    opt=torch.optim.AdamW([v],lr=.003,weight_decay=.0001)
    history=[]
    gate=[]
    def predict(i,training):
        r=cache(i)
        p=torch.tensor(r['pos'])
        mask=torch.zeros(1,len(p),dtype=torch.bool)
        x=torch.tensor(r['c5'])
        y=torch.tensor(r['c4'])
        aux=0
        if fit:
            if mode=='adaptMean':x=x+x.mean(0)
            mem=(x-mu)@beta+center
        else:
            if key.startswith('N26'):
                x=x*(1+v[:256])
            else:
                if mode=='shift':y=y.roll(len(y)//2,0)
                if mode=='same':y=x
                g=torch.full_like(x[:,:,:1],.5)
                if mode in ('local','context','weakContext','hood','permuted'):
                    a,b=[u.square().mean(2,keepdim=True).sqrt() for u in [x,y]]
                    if mode in ('hood','permuted'):
                        width=int((p[:,0,:128]==p[0,0,:128]).all(1).sum())
                        assert len(p)%width==0 and width>=3
                        perm=torch.randperm(len(p),generator=torch.Generator().manual_seed(42+int(i)))
                        def context(u):
                            part=F.avg_pool2d(u.reshape(1,1,-1,width),3,1,1,count_include_pad=False).reshape_as(u)
                            return u+(part[perm] if mode=='permuted' else part)
                        a,b=context(a),context(b)
                        emit('grid',image=int(i),width=width,permutation=perm)
                    elif mode!='local':
                        a=a+a.mean()
                        b=b+b.mean()
                    g=(v[256]+v[257]*a+v[258]*b).sigmoid()
                if mode=='weakContext':
                    delta=g*y*v[:256]
                else:
                    delta=g*y*(1+v[:256])
                    delta=delta*.05*x.norm()/delta.norm().clamp_min(1e-8)
                if not training:
                    gate.append(float(g.std()))
                    emit('gate',index=int(i),sd=gate[-1],relative=float(delta.norm()/x.norm()),values=g)
                x=x+delta
            mem=tr.encoder(x,src_key_padding_mask=mask,pos=p)
            if training and key.startswith('N26'):
                teacher=np.load(P['dc']/f'{i}.npz')
                def loss(t,k):
                    return (1-F.cosine_similarity(t,torch.tensor(teacher[k]),dim=-1)).mean()
                neck=loss(x,'x')
                enc=loss(mem,'m')
                both=neck+enc
                selected=dict(both=both,neck=neck,encoder=enc)[mode]
                def grad(z):return torch.autograd.grad(z,v,retain_graph=True)[0]
                total=grad(both).norm()
                raw=grad(selected).norm()
                factor=(total/raw.clamp_min(1e-10)).detach()
                aux=selected*factor
                emit('norm',index=int(i),both=float(total),before=float(raw),scale=float(factor))
        hs=tr.decoder(torch.zeros_like(q),mem,memory_key_padding_mask=mask,pos=p,query_pos=q)[:,:,0]
        return *apply(net.class_embed(hs),net.bbox_embed(hs).sigmoid(),v[-96:]),aux
    if not fit:
        for j,batch in enumerate(order.reshape(32,4)):
            opt.zero_grad()
            for i in batch:
                _,_,g,y=data[i]
                l,b,aux=predict(i,True)
                loss=[]
                for h in range(len(l)):
                    k,_=match(l[h],b[h],g,y)
                    loss.append(ce(l[h],k,y)+reg(b[h],k,g))
                obj=aux+loss[-1]+torch.stack(loss[:-1]).mean()
                (obj/4).backward()
            grad=v.grad.clone()
            norm=torch.nn.utils.clip_grad_norm_([v],.1,error_if_nonfinite=True)
            opt.step()
            history.append(torch.stack([grad,v.grad,v.detach(),opt.state[v]['exp_avg'],opt.state[v]['exp_avg_sq']]))
            emit('step',step=j,batch=batch,norm=float(norm),gateGradient=grad[256:259])
        pack('history',states=torch.stack(history))
    zs=[]
    with torch.no_grad():
        for i in range(128,160 if fit else 256):
            l,b,_=predict(i,False)
            zs.append(decode(l[-1],b[-1],torch.tensor([rows[i]['width'],rows[i]['height']]*2)))
    metrics=finish(zs)
    if mode=='both' and key!='N26newOrder':
        ref=json.load(open(P['ref']/'summary.json'))['32']
        assert abs(metrics['AP']-ref['AP'])<.001,(metrics,ref)
    return dict(metrics=metrics,meanSpatialSD=float(np.mean(gate)) if gate else None)


if __name__=='__main__':
    save(dict(N40=alt,N21=alt,N22=teach,N23=control,N24=control,N25=features,N26=features)[key[:3]]())
