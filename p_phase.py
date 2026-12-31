"""P36. Within-image balanced distance and phase exchanges on actual frozen encoder inputs."""
from itertools import product
from p_eval import *

rows[:] = gt.dataset['images'][128:192]
assert json.loads((P['gate']/'summary.json').read_bytes())['passed']
grid = [e for f in sorted(P['gate'].glob('events-*.jsonl'))
        for e in map(json.loads, f.open()) if e['phase']=='grid']
assert len(grid)==64 and [g['image'] for g in grid]==[r['id'] for r in rows]
assert [r['id'] for r in rows]==json.loads(P['split'].read_bytes())[640:704]
torch.set_num_threads(4)
net=model()
tr=net.transformer
q=net.query_embed.weight[:,None]
arms=list(product(range(2),repeat=4))


def tag(arm):
    return 's'+''.join(map(str,arm))


def schedule(g,arm):
    c,n,m,s=arm  # absolute core phase, near sync, medium sync, far pair orientation
    far=[g['one'],g['two']] if g['k'] else [[],[]]
    result=[]
    for layer in range(4):
        aligned=layer%2==c
        kept=g.get('fixed',g['last'])+(g['core'] if aligned else g.get('reserve',[]))
        kept+=g.get('near',[]) if aligned==bool(n) else far[s]
        kept+=g.get('medium',[]) if aligned==bool(m) else far[1-s]
        assert len(kept)==len(set(kept))==g['n']
        result.append(tuple(sorted(kept)))
    assert result[0]==result[2] and result[1]==result[3]
    assert len(set(result[0])^set(result[1]))==6*g['k']
    result.append(tuple(sorted(g['last'])))
    return tuple(result)


def replay(first,seq,p,mask,r):
    u=first.clone()
    for layer,slots in zip(tr.encoder.layers[1:],seq,strict=True):
        idx=list(slots)
        u[idx]=layer(u,src_key_padding_mask=mask,pos=p)[idx]
    h=torch.zeros_like(q)
    for layer in tr.decoder.layers:
        h=layer(h,u,memory_key_padding_mask=mask,pos=p,query_pos=q)
    x=tr.decoder.norm(h)[:,0]
    return decode(net.class_embed(x),net.bbox_embed(x).sigmoid(),torch.tensor([r['width'],r['height']]*2)).numpy()


predictions=defaultdict(list)
with torch.inference_mode():
    for i,(r,g) in enumerate(zip(rows,grid,strict=True)):
        st=unpack(P['gate']/('input'+str(i)))
        x,p,mask=[torch.from_numpy(st[key]) for key in ('m','p','mask')]
        assert not mask.any() and st['shape'].tolist()==g['shape'] and len(x)==np.prod(g['shape'])
        first=tr.encoder.layers[0](x,src_key_padding_mask=mask,pos=p)
        seq={arm:schedule(g,arm) for arm in arms}
        for c,s in product(range(2),repeat=2):
            # Within this pair only near versus middle exchange time slots.
            for a,b in zip(seq[c,1,0,s][:4],seq[c,0,1,1-s][:4],strict=True):
                assert set(a)^set(b)==set(g.get('near',[])+g.get('medium',[]))
        seen={}
        values={}
        for arm,layers in seq.items():
            if layers not in seen:
                seen[layers]=tag(arm)
                z=replay(first,layers,p,mask,r)
                assert np.isfinite(z).all()
                values[tag(arm)]=z
            z=values[seen[layers]]
            predictions[arm].append(z)
            emit('schedule',step=i,image=r['id'],arm=tag(arm),source=seen[layers],
                 slots=layers,hits=counts(z,r))
        assert len(seen)==(12 if g['k'] else 1)
        pack('raw'+str(i),**values)
        print('image',i,r['id'],len(seen),flush=True)

torch.set_num_threads(1)
w=draw(len(rows))
data={}
metrics={}
seen={}
hits_by_arm={}
for arm,zs in predictions.items():
    key=hashlib.sha256(np.stack(zs).tobytes()).hexdigest()
    if key in seen:
        other=seen[key]
        data[arm]=data[other]
        metrics[tag(arm)]=metrics[tag(other)]
        hits_by_arm[arm]=hits_by_arm[other]
        continue
    seen[key]=arm
    metric,ev=score(zs,tag(arm))
    ap=bootstrap_ap(ev,w)
    assert abs(ap[0]-metric['AP'])<1.e-6
    hits=np.stack([counts(z,r) for z,r in zip(zs,rows,strict=True)])
    hits_by_arm[arm]=hits[:,2]
    metrics[tag(arm)]=dict(metric,hits=hits.sum(0))
    data[arm]=np.column_stack([ap,(w@hits)[:,[2,0,1]]])
pack('resamples',**{tag(k):v for k,v in data.items()})
contrasts={}
def record(label,values):
    contrasts[label]=dict(point=values[0],interval=ci(values[1:]))
    emit('contrast',contrast=label,**contrasts[label])
    return values

near=[]
middle=[]
distance=[]
changed=np.zeros(len(rows),bool)
for c,s in product(range(2),repeat=2):
    key=str(c)+str(s)
    # Hold every other group fixed apart from the designated matched far fillers.
    a=record('near'+key,sum(data[c,1,m,s]-data[c,0,m,s] for m in range(2))/2)
    b=record('middle'+key,sum(data[c,n,1,s]-data[c,n,0,s] for n in range(2))/2)
    x,y=(c,1,0,s),(c,0,1,1-s)
    d=record('nearMinusMiddle'+key,data[x]-data[y])
    changed|=hits_by_arm[x]!=hits_by_arm[y]
    near.append(a)
    middle.append(b)
    distance.append(d)
A,B,D=[record(k,np.mean(v,axis=0)) for k,v in
       [('near',near),('middle',middle),('nearMinusMiddle',distance)]]
assert np.allclose(D,A-B)
absolute=record('nearLateMinusEarly',np.mean(near[2:],axis=0)/2-np.mean(near[:2],axis=0)/2)
record('coreLateMinusEarly',np.mean([data[1,n,m,s]-data[0,1-n,1-m,s]
                                       for n,m,s in product(range(2),repeat=3)],axis=0))
pack('effects',near=A,middle=B,distance=D,late=absolute,small_changed=changed)
report(dict(metrics=metrics,contrasts=contrasts,columns=['AP','small50','all50','all75'],
            small_changed_images=int(changed.sum()),unique=len(seen)))
