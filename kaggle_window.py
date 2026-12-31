"""Optional, unexecuted CUDA ablation. Launch through ledger.py after private staging."""
from screen import *
import signal

signal.alarm(1800)
assert torch.cuda.is_available() and cfg['seed']==42
assert hashlib.sha256(P['weights'].read_bytes()).hexdigest()=='e632da11ec76ae67bac2f8579fbed3724e08dead7d200ca13e019b197784eadc'
torch.set_num_threads(1)
torch.backends.cudnn.benchmark=False
torch.backends.cuda.matmul.allow_tf32=False
torch.backends.cudnn.allow_tf32=False
items=json.load(open(P['ann']))['images'][:32]
ids=json.load(open(P['split']))[512:544]
assert [r['id'] for r in items]==ids
hashes={e['image']:e['sha'] for f in P['source'].glob('events-*.jsonl') for e in map(json.loads,f.open()) if e['phase']=='source'}
assert len(hashes)==488
for r in items:
    assert hashlib.sha256((P['images']/r['file_name']).read_bytes()).hexdigest()==hashes[r['id']]
from torchvision.transforms.functional import resize as rescale
net=model().cuda()
emit('device',model=torch.cuda.get_device_name(),driver=torch.version.cuda,torch=torch.__version__,
     cudnn=torch.backends.cudnn.version(),threads=torch.get_num_threads(),ids=ids)
def forward(x,scale,l=0,t=0):
    height,width=x.shape[-2:]
    pred=net([x.cuda()])
    z=decode(pred['pred_logits'][0].cpu(),pred['pred_boxes'][0].cpu(),torch.tensor([width,height]*2)).numpy()
    z[:,2:]=(z[:,2:]+np.array([l,t]*2))*scale
    return z
def owned(z,rect):
    xx,yy=((z[:,2:4]+z[:,4:])*.5).T
    a,b,c,d=rect
    return (xx>=a)&(xx<c)&(yy>=b)&(yy<d)
def invoke(arm,x,r):
    h,w=x.shape[-2:]
    hh,ww=round(h*5/9),round(w*5/9)
    def scale(h,w):return np.array([r['width']/w,r['height']/h]*2)
    if arm=='equal':
        a,b=round(2**.5*hh),round(2**.5*ww)
        z=forward(rescale(x,[a,b],antialias=True),scale(a,b))
        return -1,z
    low=forward(rescale(x,[hh,ww],antialias=True),scale(hh,ww))
    windows=[(l,t) for l in [0,w-ww] for t in [0,h-hh]]
    rect=[np.array([l,t,l+ww,t+hh])*scale(h,w) for l,t in windows]
    mask=np.stack([owned(low,v) for v in rect])
    p=low[:,0]
    area=np.maximum(0,low[:,4:]-low[:,2:4]).prod(1)*hh*ww/(r['width']*r['height'])
    value=(p>=.1)*p*(1-p)/(1+area/1024)
    j=int(np.argmax(mask@value))
    l,t=windows[j]
    crop=forward(x[:,t:t+hh,l:l+ww],scale(h,w),l,t)
    out=np.concatenate([low[~mask[j]],crop[owned(crop,rect[j])]])
    return j,out[np.argsort(-out[:,0],kind='stable')[:100]]
samples=[]
with torch.inference_mode():
    for i,r in enumerate(items):
        x=prep(Image.open(P['images']/r['file_name']).convert('RGB'))
        pairs=[]
        for j in range(-2,10):
            ns={}
            order=['equal','utility'] if j%2==0 else ['utility','equal']
            for arm in order:
                torch.cuda.synchronize()
                stamp=time.perf_counter_ns()
                selected,pred=invoke(arm,x,r)
                torch.cuda.synchronize()
                ns[arm]=time.perf_counter_ns()-stamp
                assert np.isfinite(pred).all() and len(pred)<=100
                emit('timed',step=i,image=r['id'],pair=j,arm=arm,ns=ns[arm],selected=selected,pred=pred)
            if j>=0:pairs.append([ns['utility'],ns['equal']])
        samples.append(pairs)
data=np.array(samples,dtype='i8')
pack('timings',ns=data)
ratio=data[:,:,0]/data[:,:,1]
v=np.median(ratio.reshape(32,5,2),axis=1)
save(dict(images=len(v),median=np.median(v,axis=0).tolist(),faster=(v<1).sum(0).tolist(),
          peak_allocated=torch.cuda.max_memory_allocated()))
