"""One-layer partial interventions. Read the four original endpoint predictions directly."""
from p_eval import *
import torch.nn.functional as F
torch.set_num_threads(3)
net=model()
dec=net.transformer.decoder
q=net.query_embed.weight[:,None]
rows[:]=rows[:128]
groups=defaultdict(list)
expected=[e['image'] for f in sorted(P['cache'].glob('events-*.jsonl')) for e in map(json.loads,f.open()) if e['phase']=='forward']
assert [r['id'] for r in rows]==expected[:128]
for prefix,offset in [('first',0),('second',64)]:
    images=[e['image'] for f in sorted(P[prefix].glob('events-*.jsonl')) for e in map(json.loads,f.open()) if e['phase']=='arm' and e['arm']=='full']
    assert images==expected[offset:offset+64]
    for name,arm in [('00','full'),('02','norm4'),('20','direction4'),('22','both4')]:
        groups[name].extend(unpack(P[prefix]/arm)['z'])
def norm(x):return x.norm(dim=-1,keepdim=True)
with torch.inference_mode():
    for i,r in enumerate(rows):
        state=unpack(P['cache']/('state'+str(i)))
        h,mem,p=[torch.from_numpy(state[k]) for k in ('u','mem','p')]
        mask=torch.zeros(1,len(p),dtype=torch.bool)
        layer=dec.layers[3]
        a=layer.self_attn(h+q,h+q,value=h)[0]
        b=layer.self_attn(h+q,h+q,value=h,attn_mask=~torch.eye(100,dtype=torch.bool))[0]
        assert min(float(norm(a).min()),float(norm(b).min()))>0
        u,v=a/norm(a),b/norm(b)
        assert norm(u+v).min()>1.e-6
        assert np.array_equal(full(i,r)[-1],groups['00'][i])
        for ka,kb in [(0,1),(1,0),(1,1),(1,2),(2,1)]:
            direction=[u,(u+v)/norm(u+v),v][ka]
            length=[norm(a),(norm(a)+norm(b))*.5,norm(b)][kb]
            vector=direction*length
            hook=layer.self_attn.register_forward_hook(lambda m,x,y:(vector,y[1]))
            out=h
            try:
                for l in dec.layers[3:]:out=l(out,mem,memory_key_padding_mask=mask,pos=p,query_pos=q)
            finally:
                hook.remove()
            x=dec.norm(out)[:,0]
            z=decode(net.class_embed(x),net.bbox_embed(x).sigmoid(),torch.tensor([r['width'],r['height']]*2)).numpy()
            name=str(ka)+str(kb)
            groups[name].append(z)
            emit('midpoint',step=i,image=r['id'],arm=name,norm=length,cos=F.cosine_similarity(direction,u,dim=-1),prediction=z)
torch.set_num_threads(1)
w=draw(len(rows))
m={}
samples={}
for name,zs in groups.items():
    metric,ev=score(zs,name)
    samples[name]=bootstrap_ap(ev,w)
    assert abs(samples[name][0]-metric['AP'])<1.e-6
    m[name]=metric
pack('resamples',**samples)
contrasts={}
for ka,kb in [('1','1'),('2','1'),('1','2'),('2','2')]:
    interaction=samples[ka+kb]-samples[ka+'0']-samples['0'+kb]+samples['00']
    contrasts[ka+kb]=[interaction[0],ci(interaction[1:])]
for name,a,b in [('halfDirectionMinusHalfNorm','10','01'),('directionMinusNorm','20','02')]:
    v=samples[a]-samples[b]
    contrasts[name]=[v[0],ci(v[1:])]
report(dict(metrics=m,interaction=contrasts))
