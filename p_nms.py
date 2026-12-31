"""Cross-check score caps and NMS on exactly the same development images."""
from p_eval import *
from torchvision.ops import batched_nms
zs=defaultdict(list)
density=[]
for i,r in enumerate(rows):
    b,y,area=objects(r)
    density.append(len(y))
    for name,z in [('detr',full(i,r)[-1]),('rt',unpack(P['rtcache']/('raw'+str(i)))['z'])]:
        ix=np.argsort(-z[:,0],kind='stable')
        for cap in [50,100]:
            v=z[ix[:cap]]
            for t in [1.,.7,.5]:
                idx=np.arange(cap) if t==1 else batched_nms(torch.tensor(v[:,2:] - v[:,2:].min()),torch.tensor(v[:,0]),torch.tensor(v[:,1]).long(),t).numpy()
                tag=name+str(cap)+'_'+str(t)
                zs[tag].append(v[idx])
                emit('filter',step=i,image=r['id'],arm=tag,indices=ix[:cap][idx],hit=counts(v[idx],r))
w=draw(len(rows))
res={}
for tag,arm in zs.items():
    metrics,ev=score(arm,tag)
    hits=np.stack([counts(z,r)[:2] for r,z in zip(rows,arm)])
    dense=np.array(density)>=10
    values=np.column_stack([hits*dense[:,None],hits*~dense[:,None]])
    s=w@values
    name=tag.split('_')[0]
    if tag.endswith('_1.0'):base=s
    res[tag]=[metrics,s[0],(s-base)[0],ci((s-base)[1:])]
report(res)
