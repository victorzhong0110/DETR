"""Shared development forward. Store per-image outputs immediately, including prefix states."""
from screen import *
import signal

torch.set_num_threads(4)
signal.alarm(1800)
extra=cfg['protocol']=='P18'
window=slice(512,1000) if extra else slice(256,512)
rows=json.load(open(P['ann']))['images']
if not extra:rows=rows[window]
assert len(rows)==(488 if extra else 256) and [r['id'] for r in rows]==json.load(open(P['split']))[window]
net=model()
tr=net.transformer
dec=tr.decoder
q=net.query_embed.weight[:,None]
def head(h):
    x=dec.norm(h)[:,0]
    return torch.cat([net.class_embed(x),net.bbox_embed(x).sigmoid()],1)
def run(i,r):
    t=time.monotonic()
    im=Image.open(P['images']/r['file_name']).convert('RGB')
    assert im.size==(r['width'],r['height'])
    feats,pos=net.backbone(nested_tensor_from_tensor_list([prep(im)]))
    src,mask=feats[-1].decompose()
    shape=src.shape[-2:]
    p=pos[-1].flatten(2).permute(2,0,1)
    m=net.input_proj(src).flatten(2).permute(2,0,1)
    mask=mask.flatten(1)
    assert not mask.any()
    mem=tr.encoder(m,src_key_padding_mask=mask,pos=p)
    h=torch.zeros_like(q)
    a=[]
    for j,l in enumerate(dec.layers):
        h=l(h,mem,memory_key_padding_mask=mask,pos=p,query_pos=q)
        a.append(head(h))
        if j==2: prefix=h
    a=torch.stack(a)
    assert torch.isfinite(a).all()
    if not extra and i<128:
        pack('state'+str(i),shape=np.array(shape),mem=mem,p=p,u=prefix,**({'m':m} if i<64 else {}))
    pack('layers'+str(i),a=a)
    s,c=a[2,:,:92].softmax(-1)[:,:91].max(1)
    b=box_convert(a[2,:,92:],'cxcywh','xyxy')
    order=s.argsort(descending=True,stable=True)
    kept=batched_nms(b+1,s,c,.7)
    distinct=torch.cat([kept,order[~torch.isin(order,kept)]])
    z={}
    slots={}
    for key,ix in [('top',order),('distinct',distinct)]:
        for n in [25,50,75]:
            k=ix[:n]
            u=prefix[k]
            for layer in dec.layers[3:]:
                u=layer(u,mem,memory_key_padding_mask=mask,pos=p,query_pos=q[k])
            tag=key+str(n)
            result=head(u)
            assert torch.isfinite(result).all()
            z[tag]=decode(result[:,:92],result[:,92:],torch.tensor(im.size*2))
            slots[tag]=k
    pack('quota'+str(i),**z)
    emit('forward',step=i,image=r['id'],shape=list(shape),density=int((s>=.1).sum()),slots=slots,seconds=time.monotonic()-t)
with torch.inference_mode():
    for i,r in enumerate(rows):run(i,r)
save(dict(images=len(rows),layers=6,arms=6))
