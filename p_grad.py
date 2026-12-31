"""Extend N40 without forwarding any of the within-train reference images."""
from screen import *
from util.box_ops import generalized_box_iou as giou, box_cxcywh_to_xyxy as xy, box_xyxy_to_cxcywh as cx
import torch.nn.functional as F
import signal

signal.alarm(600)
torch.set_num_threads(4)
gt=COCO(str(P['subset']))
rows=gt.dataset['images']
net=model()
states=[]
net.class_embed.register_forward_hook(lambda mod,args,res: states.append(args[0][-1,0]))
def load(i):
    if i>=512:
        a=unpack(P['prev']/('image'+str(i-384)))
        return tuple(torch.tensor(a[k]) for k in ('a','b','h'))
    states.clear()
    im=Image.open(P['pics']/rows[i]['file_name']).convert('RGB')
    with torch.no_grad():v=net([prep(im)])
    a,b,x=v['pred_logits'],v['pred_boxes'],states[-1]
    pack('image'+str(i),a=a,b=b,h=x)
    return a,b,x
def gradient(i):
    r=rows[i]
    ann=[o for o in gt.imgToAnns[r['id']] if not o['iscrowd'] and o['area']>0]
    y=torch.tensor([o['category_id'] for o in ann],dtype=torch.long)
    g=cx((box_convert(torch.tensor([o['bbox'] for o in ann]).float().reshape(-1,4),'xywh','xyxy')/torch.tensor([r['width'],r['height']]*2)).clamp(0,1))
    a,b,x=load(i)
    a,b=a[-1],b[-1]
    assert x.shape==(100,256) and (net.class_embed(x)-a).abs().max()<.001
    c=5*torch.cdist(b,g,p=1)-2*giou(xy(b),xy(g))-a.softmax(1)[:,y]
    k=torch.tensor(linear_sum_assignment(c.T.numpy())[1])
    def grad(t):
        lab=torch.full((100,),91)
        lab[t]=y
        w=torch.where(lab==91,.1,1.)
        d=(a.softmax(1)-F.one_hot(lab,92))*w[:,None]
        return (d.T@torch.column_stack([x,torch.ones(100)])).flatten()
    if i>=512:
        emit('probe',step=i,image=r['id'],slots=k)
        return grad(k)
    best=None
    for j,s in enumerate(k):
        other=c.clone()
        other[s,j]=torch.inf
        cand=torch.tensor(linear_sum_assignment(other.T.numpy())[1])
        idx=torch.arange(len(k))
        gap=float((c[cand,idx]-c[k,idx]).sum())
        if best is None or gap<best[0]:best=gap,cand
    t=best[1] if best and best[0]/int((best[1]!=k).sum())<=.13517 else k
    emit('alternative',step=i,image=r['id'],k=k,t=t,gap=best[0] if best else None)
    return grad(k),grad(t)
prior=[e for f in sorted(P['prev'].glob('events-*.jsonl')) for e in map(json.loads,f.open())]
assert [e['image'] for e in prior if e['phase']=='feature' and e['step']>=128]==[r['id'] for r in rows[512:]]
old=[e['delta'] for e in prior if e['phase']=='batch']
assert len(old)==17 and np.allclose(np.mean(old,0),json.load(open(P['prev']/'summary.json'))['mean'])
target=torch.stack([gradient(i) for i in range(512,640)]).sum(0)
new=[]
for i in range(128,160,4):
    a,b=[torch.stack(v).sum(0) for v in zip(*(gradient(j) for j in range(i,i+4)))]
    active_batch=not torch.equal(a,b)
    diff=[float(F.cosine_similarity(b[s],target[s],dim=0)-F.cosine_similarity(a[s],target[s],dim=0)) for s in (slice(None),slice(256,None,257))]
    emit('batch',step=i,delta=diff,changed=active_batch)
    if active_batch:new.append(diff)
rng=np.random.default_rng(42)
def report(vals,name):
    if not vals:return dict(active=0)
    draw=rng.integers(0,len(vals),size=(2000,len(vals)))
    pack(name,draw=draw,delta=np.array(vals))
    return dict(active=len(vals),mean=np.mean(vals,0).tolist(),interval=np.quantile(np.array(vals)[draw].mean(1),[.025,.975],axis=0).tolist())
save(dict(extended=report(old+new,'joint'),extra=report(new,'new')))
