from screen import *
torch.set_num_threads(2)
gt=COCO(str(P['subset']));rows=gt.dataset['images'][512:]
net=model();tr=net.transformer
bits=cfg['parameters']['bits'];module=cfg['parameters']['module']
@torch.no_grad()
def predict():
 if bits:
  for name,w in getattr(tr,module).named_parameters():
   if w.ndim!=2:continue
   n=2**(bits-1)-1;scale=w.abs().amax(1,keepdim=True).clamp_min(1e-12)/n
   y=(w/scale).round().clamp(-n,n)*scale
   emit('weight',parameter=name,scale=scale,relative=float((w-y).norm()/w.norm()))
   w.copy_(y)
 zs=[];q=net.query_embed.weight[:,None]
 for j,r in enumerate(rows):
  f=np.load(P['features']/f'{128+j}.npz')
  x,pos=torch.tensor(f['c5']),torch.tensor(f['pos'])
  mask=torch.zeros(1,len(x),dtype=torch.bool)
  mem=tr.encoder(x,src_key_padding_mask=mask,pos=pos)
  h=tr.decoder(torch.zeros_like(q),mem,memory_key_padding_mask=mask,pos=pos,query_pos=q)[-1,:,0]
  l,b=net.class_embed(h),net.bbox_embed(h).sigmoid()
  err=max(float((l-torch.tensor(f['a'][-1])).abs().max()),float((b-torch.tensor(f['b'][-1])).abs().max()))
  emit('prediction',step=j,image=r['id'],maxError=err)
  if not bits:assert err<=1e-5
  zs.append(decode(l,b,torch.tensor([r['width'],r['height']]*2)))
 pack('pred',z=torch.stack(zs))
 result=evaluate(rows,zs,gt)
 ref=json.load(open(P['base']))
 if not bits:assert result==ref
 result['retention']=result['AP']/ref['AP']
 save(result)
predict()
