"""Apply archived N25 adapter states to 320/533 grids without fitting."""
from p_eval import *
import torch.nn.functional as F
torch.set_num_threads(3)
net=model()
tr=net.transformer
q=net.query_embed.weight[:,None]
params={k:torch.from_numpy(unpack(v/'history')['states'][-1,2]) for k,v in P.items() if k in ('aligned','same','shift','local','context','hood','permuted')}
assert all(v.shape==(355,) for v in params.values())
if 'hood' in params:
    params.update(shuffle=params['hood'],mean=params['hood'])
groups=defaultdict(list)
sds=defaultdict(list)
with torch.no_grad():
    for i,r in enumerate(rows):
        a=unpack(P['features']/('grid'+str(i)))
        x,y,p=[torch.from_numpy(a[k]) for k in ('c5','c4','pos')]
        w=int(a['width'])
        assert w>=3 and len(p)%w==0
        inputs=[]
        for arm,v in params.items():
            t=y.roll(len(y)//2,0) if arm=='shift' else (x if arm=='same' else y)
            g=torch.full_like(x[:,:,:1],.5)
            if arm not in ('aligned','shift','same'):
                perm=torch.randperm(len(p),generator=torch.Generator().manual_seed(42+i))
                def transform(z):
                    u=z.square().mean(2,keepdim=True).sqrt()
                    if arm=='local':return u
                    if arm=='context':return u+u.mean()
                    hood=F.avg_pool2d(u.reshape(1,1,-1,w),3,1,1,count_include_pad=False).reshape_as(u)
                    return u+(hood[perm] if arm in ('permuted','shuffle') else hood)
                g=(v[256]+v[257]*transform(x)+v[258]*transform(t)).sigmoid()
                if arm=='mean':g=g.mean().expand_as(g)
                emit('gate',step=i,image=r['id'],arm=arm,g=g,perm=perm if arm in ('permuted','shuffle') else None)
            sds[arm].append(float(g.std()))
            delta=g*t*(1+v[:256])
            inputs.append(x+delta*.05*x.norm()/delta.norm().clamp_min(1e-8))
        batch=len(inputs)
        pos=p.repeat(1,batch,1)
        mask=torch.zeros(batch,len(pos),dtype=torch.bool)
        mem=tr.encoder(torch.cat(inputs,1),src_key_padding_mask=mask,pos=pos)
        query=q.repeat(1,batch,1)
        h=tr.decoder(torch.zeros_like(query),mem,memory_key_padding_mask=mask,pos=pos,query_pos=query)[-1]
        assert h.shape==(100,batch,256)
        for (arm,v),hs in zip(params.items(),h.transpose(0,1),strict=True):
            l=net.class_embed(hs)+v[-96:-4]
            b=(torch.logit(net.bbox_embed(hs).sigmoid().clamp(1.e-7,1-1.e-7))+v[-4:]).sigmoid()
            z=decode(l,b,torch.tensor([r['width'],r['height']]*2)).numpy()
            groups[arm].append(z)
            emit('projection',step=i,image=r['id'],arm=arm,hit=counts(z,r))
torch.set_num_threads(1)
w=draw(len(rows))
metrics={}
values={}
for arm,zs in groups.items():
    pack(arm,z=np.stack(zs))
    m,ev=score(zs,arm,True)
    strict=bootstrap_ap(ev,w,1,[5])
    small=bootstrap_ap(ev,w,1)
    assert abs(strict[0]-m['APS75'])<1.e-6 and abs(small[0]-m['APS'])<1.e-6
    hits=w@np.stack([counts(z,r) for z,r in zip(zs,rows)])
    values[arm]=np.column_stack([strict,small,hits[:,3:],w@np.array(sds[arm])/len(rows)])
    metrics[arm]=dict(m,sd=np.mean(sds[arm]),hit=hits[0])
pack('resamples',**values)
delta={}
for arm,controls in [('aligned',['shift','same']),('hood',['local','permuted','mean','shuffle','aligned'])]:
    if arm not in values:continue
    for k in controls:
        d=values[arm]-values[k]
        delta[arm+'-'+k]=[d[0],ci(d[1:])]
report(dict(smallImages=sum(np.any(objects(r)[2]<1024) for r in rows),metrics=metrics,contrasts=delta))
