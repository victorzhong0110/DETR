"""Extract a new independent-of-adapter development grid. No parameter updates."""
from screen import *
import signal
signal.alarm(900)
torch.set_num_threads(3)
net=model()
net.backbone[0].body.return_layers={'layer3':'c4','layer4':'c5'}
rows=json.load(open(P['ann']))['images'][256:512]
def flat(a):return a.flatten(2).permute(2,0,1)
with torch.inference_mode():
    for i,r in enumerate(rows):
        im=Image.open(P['images']/r['file_name']).convert('RGB')
        x=prep(im,320,533)
        feats,pos=net.backbone(nested_tensor_from_tensor_list([x]))
        c5=net.input_proj(feats[-1].tensors)
        c4=torch.nn.functional.adaptive_avg_pool2d(feats[-2].tensors,c5.shape[-2:]).reshape(1,256,4,*c5.shape[-2:]).mean(2)
        assert not feats[-1].mask.any() and c4.shape==c5.shape
        pack('grid'+str(i),c5=flat(c5),c4=flat(c4),pos=flat(pos[-1]),width=np.array(c5.shape[-1]))
        emit('grid',step=i,image=r['id'],shape=list(c5.shape))
save(dict(n=len(rows)))
