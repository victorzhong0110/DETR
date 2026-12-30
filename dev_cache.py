from screen import *
torch.set_num_threads(1)
net=model();net.backbone[0].body.return_layers={'layer3':'c4','layer4':'c5'}
tr=net.transformer;dest=Path('../data')/active().name;dest.mkdir()
ann=json.load(open(P['subset']));rows=ann['images'][:128]+ann['images'][512:]
zs=[];third=[]
ref=np.concatenate([unpack(P['source']/('cache'+str(i)))['z'] for i in range(8)])
errors=[]
with torch.no_grad():
 for j,r in enumerate(rows):
  im=Image.open(P['pics']/r['file_name']).convert('RGB');w,h=im.size
  x=prep(im,320,533);t=time.monotonic()
  feats,pos=net.backbone(nested_tensor_from_tensor_list([x]))
  c5=net.input_proj(feats[-1].tensors)
  c4=torch.nn.functional.adaptive_avg_pool2d(feats[-2].tensors,c5.shape[-2:]).reshape(1,256,4,*c5.shape[-2:]).mean(2)
  def flat(a):return a.flatten(2).permute(2,0,1)
  mask=feats[-1].mask.flatten(1);assert not mask.any()
  m=tr.encoder(flat(c5),src_key_padding_mask=mask,pos=flat(pos[-1]))
  q=net.query_embed.weight[:,None];hs=tr.decoder(torch.zeros_like(q),m,memory_key_padding_mask=mask,pos=flat(pos[-1]),query_pos=q)[:,:,0]
  a=net.class_embed(hs);b=net.bbox_embed(hs).sigmoid()
  z=decode(a[-1],b[-1],torch.tensor([w,h]*2));zs.append(z);third.append(decode(a[2],b[2],torch.tensor([w,h]*2)))
  diff=np.abs(z.numpy()-ref[j])
  errors.append(diff.max(0))
  emit('delta',step=j,maxima=errors[-1])
  f=dest/f'{j}.npz';np.savez(f,c5=flat(c5),c4=flat(c4),pos=flat(pos[-1]),a=a[[2,5]],b=b[[2,5]],h=hs[[2,5]],mem=m)
  (out/(f.name+'.b64')).open('xb').write(base64.b64encode(zlib.compress(f.read_bytes(),1)))
  emit('features',step=j,image=r['id'],shape=list(x.shape),sha256=hashlib.sha256(f.read_bytes()).hexdigest(),seconds=time.monotonic()-t)
  if j%32==31:pack('cache'+str(j//32),z=torch.stack(zs[-32:]),third=torch.stack(third[-32:]))
 res=evaluate(rows[128:],zs[128:],COCO(str(P['subset'])))
 err=np.max(errors,0)
 print(err,res)
 assert err[1]==0 and err[0]<.001 and max(err[2:])<.1 and abs(res['AP']-41.018905)<.001
 save(dict(metrics=res,maxError=err.tolist(),cache=str(dest)))
