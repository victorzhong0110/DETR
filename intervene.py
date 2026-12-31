from screen import *
torch.set_num_threads(1)
enc=mode in ('energy','random','oracle')
rows=json.load(open(P['ids']))[:32 if enc else 64];gt=COCO(str(P['ann']))
t=unpack(P['ref']/'orig');z3=torch.tensor(t['third']);z6=torch.tensor(t['z'])
zs=[];coverage=[]
gen=torch.Generator().manual_seed(42)
if mode in ['denseK','permK']:
 order=(z3[:,:,0]>=.1).sum(1).argsort(stable=True,descending=True) if mode=='denseK' else torch.randperm(64,generator=gen)
 x=[unpack(P[a]/'pred')['z'] for a in ['small','large']]
 for j,r in enumerate(rows):
  b=int(j in order[:32]);zs.append(torch.tensor(x[b][j]));emit('budget',step=j,k=len(zs[-1]),density=int((z3[j,:,0]>=.1).sum()))
else:
 net=model();tr=net.transformer;dec=tr.decoder
 with torch.no_grad():
  for j,r in enumerate(rows):
   src=np.load(P['prefix']/f'{j}.npz');m,p,mem,u=[torch.tensor(src[v]) for v in ['m','p','mem','u']]
   mask=torch.zeros(1,len(p),dtype=torch.bool);q=net.query_embed.weight[:,None]
   w,h=r['width'],r['height'];wh=torch.tensor([w,h]*2)
   if enc:
    a,b=src['shape'];g=torch.tensor([v['bbox'] for v in gt.imgToAnns[r['id']] if not v['iscrowd']]).reshape(-1,4)/wh
    yy,xx=torch.meshgrid((torch.arange(a)+.5)/a,(torch.arange(b)+.5)/b,indexing='ij');xy=torch.stack([xx,yy],2).reshape(-1,1,2)
    inside=((xy>=g[:,:2])&(xy<g[:,:2]+g[:,2:])).all(-1)
    buf=[];hook=tr.encoder.layers[0].norm1.register_forward_pre_hook(lambda _,v:buf.append(v[0].norm(dim=-1).flatten()))
    mem=tr.encoder.layers[0](m,src_key_padding_mask=mask,pos=p);hook.remove()
    rank=buf[0] if mode=='energy' else torch.rand(len(p),generator=gen)+(inside.any(1).float() if mode=='oracle' else 0)
    k=rank.argsort(descending=True,stable=True)[:round(.3*len(p))]
    coverage.append([int(inside[k].any(0).sum()),len(g)])
    for layer in tr.encoder.layers[1:]:
     new=layer(mem,src_key_padding_mask=mask,pos=p);mem[k]=new[k]
    u=torch.zeros_like(q);layers=dec.layers
   else:
    s,c=z3[j,:,0],z3[j,:,1].long();boxes=z3[j,:,2:]/wh;ix=s.argsort(descending=True,stable=True)
    n=int(mode[-2:]);k=ix[:n]
    if not mode.startswith('top'):
     kept=batched_nms(boxes+1,s,c,.7)
     k=torch.cat([kept,ix[~torch.isin(ix,kept)]])[:n]
     if mode=='strata50':
      bins=ix.argsort()//10
      k=torch.cat([group[torch.randperm(10,generator=gen)[:int((bins[k]==i).sum())]] for i,group in enumerate(ix.split(10))])
    u=u[k];q=q[k];layers=dec.layers[3:]
   for layer in layers:u=layer(u,mem,memory_key_padding_mask=mask,pos=p,query_pos=q)
   a=dec.norm(u)[:,0];z=decode(net.class_embed(a),net.bbox_embed(a).sigmoid(),wh);zs.append(z)
   emit('intervene',step=j,image=r['id'],indices=k,coverage=coverage[-1:] if enc else [])
 pack('pred',z=torch.stack(zs))
res=evaluate(rows,zs,gt)
if enc:res['covered']=np.sum(coverage,0).tolist()
save(res)
