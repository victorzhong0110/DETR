from screen import *
import torch.nn.functional as F
torch.set_num_threads(2)
args=get_args_parser().parse_args(['--device','cpu','--dilation'])
backbone.is_main_process=lambda:False
net,_,_=build_model(args)
assert hashlib.sha256(P['weights'].read_bytes()).hexdigest().startswith('f0fb7ef5')
with torch.serialization.safe_globals([__import__('argparse').Namespace]):
 net.load_state_dict(torch.load(P['weights'],map_location='cpu',weights_only=True)['model'])
net.eval()
dest=Path('../data')/active().name
dest.mkdir()
with torch.no_grad():
 for i,r in enumerate(json.load(open(P['subset']))['images'][:128]):
  im=Image.open(P['pics']/r['file_name']).convert('RGB')
  x=prep(im,320,533)
  feats,pos=net.backbone(nested_tensor_from_tensor_list([x]))
  a=net.input_proj(feats[-1].tensors)
  flat=lambda u:u.flatten(2).permute(2,0,1)
  mem=net.transformer.encoder(flat(a),src_key_padding_mask=feats[-1].mask.flatten(1),pos=flat(pos[-1]))
  size=[(d+31)//32 for d in x.shape[-2:]]
  pool=lambda u:flat(F.adaptive_avg_pool2d(u,size))
  f=dest/f'{i}.npz'
  np.savez(f,x=pool(a),m=pool(mem.permute(1,2,0).reshape_as(a)))
  emit('dc5',step=i,image=r['id'],size=size,digest=hashlib.sha256(f.read_bytes()).hexdigest())
save(dict(count=128,cache=str(dest)))
