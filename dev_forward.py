"""D32 paired within-forward interventions, original R50 checkpoint."""
from resolution_dev import *
import argparse
import torch
from PIL import Image
from main import get_args_parser
from models import build_model,backbone
from datasets.coco import make_coco_transforms
from util.misc import nested_tensor_from_tensor_list


@torch.inference_mode()
def test():
    torch.manual_seed(plan['seed'])
    torch.set_num_threads(4)
    backbone.is_main_process=lambda:False
    net=build_model(get_args_parser().parse_args(['--device','cpu']))[0]
    with torch.serialization.safe_globals([argparse.Namespace]):
        net.load_state_dict(torch.load(plan['inputs']['weights'],map_location='cpu',weights_only=True)['model'])
    net.eval()
    prep=make_coco_transforms('val')
    tr=net.transformer
    decoder=tr.decoder
    preds=defaultdict(list)
    damage={}
    if mode=='N12':
        for seed in [42,137,2027,313,701]:
            for j,l in enumerate(decoder.layers[3:]):
                w=l.self_attn.in_proj_weight
                g=torch.Generator().manual_seed(seed+j)
                idx=torch.randperm(w.numel(),generator=g)[:round(.30*w.numel())]
                damage[seed,j]=w.clone()
                damage[seed,j].view(-1)[idx]=0
    for i,(r,_) in enumerate(dev()[:32]):
        im,_=prep(Image.open(Path(plan['inputs']['images'])/r['file_name']).convert('RGB'),None)
        feats,pos=net.backbone(nested_tensor_from_tensor_list([im]))
        src,mask=feats[-1].decompose()
        p=pos[-1].flatten(2).permute(2,0,1)
        mask=mask.flatten(1)
        m=net.input_proj(src).flatten(2).permute(2,0,1)
        q=net.query_embed.weight[:,None]
        first=tr.encoder.layers[0](m,src_key_padding_mask=mask,pos=p)
        choices={'full':None}
        if mode in ('N13','N38'):
            h,w=src.shape[-2:]
            xy=np.stack(np.meshgrid((np.arange(w)+.5)/w,(np.arange(h)+.5)/h),-1).reshape(-1,1,2)
            b=objects(i)[0]/([r['width'],r['height']]*2)
            inside=((xy>=b[:,:2])&(xy<b[:,2:])).all(-1)
            core=set()
            for j in np.argsort(inside.sum(0)):
                if inside[:,j].any() and not any(inside[k,j] for k in core):
                    core.add(int(np.flatnonzero(inside[:,j])[0]))
            radius=np.linalg.norm((xy-(b[:,:2]+b[:,2:])/2)*[w,h],axis=2).min(1)
            pool=np.array(sorted(set(range(len(p)))-core))
            size=round(.3*len(p))-len(core)
            assert size>=0
            if mode=='N38':
                k=len(core)
                pool=pool[np.argsort(radius[pool],kind='stable')]
                n=size+k
                assert 2*k<=n and n+2*k<=len(p)
                near=pool[:k].tolist()
                fixed=pool[k:n-k].tolist()
                placebo=pool[-2*k:].tolist() if k else []
                last=sorted(core)+pool[:size].tolist()
                for a in range(2):
                    for d in range(2):
                        seq=[]
                        for j in range(4):
                            ids=fixed+(sorted(core) if j%2==a else placebo[:k])+(near if j%2==d else placebo[k:])
                            assert len(set(ids))==n
                            seq.append(ids)
                        name=f't{a}{d}'
                        choices[name]=seq+[last]
                        emit('schedule',step=i,arm=name,core=sorted(core),slots=choices[name])
            for name,order in [('near',radius),('random',rng.random(len(p))),('far',-radius)]:
                if mode=="N38":break
                choices[name]=sorted(core)+list(pool[np.argsort(order[pool])[:size]])
                assert np.array_equal(inside[choices[name]].any(0),inside.any(0))
                emit('grid',step=i,arm=name,core=sorted(core),slots=choices[name])
        for encoder,slots in choices.items():
            mem=first.clone()
            for level,l in enumerate(tr.encoder.layers[1:]):
                new=l(mem,src_key_padding_mask=mask,pos=p)
                if slots is None: mem=new
                elif mode=='N38':mem[slots[level]]=new[slots[level]]
                else: mem[slots]=new[slots]
            h=torch.zeros_like(q)
            for l in decoder.layers[:3]:
                h=l(h,mem,memory_key_padding_mask=mask,pos=p,query_pos=q)
            arms=[encoder]
            if mode.startswith('N37'):
                arms += [f'{kind}{j}' for kind in ('orth','neg') for j in range(3)]
            if mode=='N11':arms+=['self','scaled','random']
            if mode=='N12':arms+=[42,137,2027,313,701]
            for arm in arms:
                u=h
                for j,l in enumerate(decoder.layers[3:]):
                    def step(masked=False):
                        return l(u,mem,tgt_mask=~torch.eye(100,dtype=torch.bool) if masked else None,
                                 memory_key_padding_mask=mask,pos=p,query_pos=q)
                    if arm in (f'orth{j}',f'neg{j}'):
                        def rotate(mod,args,res):
                            v=res[0]
                            w=torch.nn.functional.normalize(v,dim=-1)
                            r=torch.randn_like(v)
                            z=torch.nn.functional.normalize(r-(w*r).sum(-1,keepdim=True)*w,dim=-1)*v.norm(dim=-1,keepdim=True)
                            if arm.startswith('neg'):z=-v
                            emit('rotation',step=i,arm=arm,maxNormError=float((v.norm(dim=-1)-z.norm(dim=-1)).abs().max()),cos=torch.nn.functional.cosine_similarity(v,z,dim=-1))
                            return z,res[1]
                        hook=l.self_attn.register_forward_hook(rotate)
                        u=step()
                        hook.remove()
                    elif arm in ('scaled','random'):
                        # Reference norm on current state, per query.
                        orig=l.self_attn(u+q,u+q,value=u)[0].norm(dim=-1,keepdim=True)
                        def adjust(mod,args,res):
                            v=res[0] if arm=='scaled' else torch.randn_like(res[0])
                            return (torch.nn.functional.normalize(v,dim=-1)*orig,res[1])
                        hook=l.self_attn.register_forward_hook(adjust)
                        u=step(True)
                        hook.remove()
                    elif isinstance(arm,int):
                        weight=l.self_attn.in_proj_weight
                        saved=weight.clone()
                        weight.copy_(damage[arm,j])
                        u=step()
                        weight.copy_(saved)
                    else:u=step(arm=='self')
                a=decoder.norm(u)[:,0]
                v=torch.cat([net.class_embed(a),net.bbox_embed(a).sigmoid()],-1).numpy()
                if arm=='full':
                    ref=layers(i)[-1]
                    err=float(abs(v-ref).max())
                    emit('baseline',step=i,image=r['id'],error=err)
                    assert err<.002 and np.array_equal(dec(v,r)[:,1],dec(ref,r)[:,1])
                z=dec(v,r)
                preds[arm].append(z)
                hit,dup=assign(z,i)
                emit('outcome',step=i,arm=arm,hits=pairs(z,i),duplicates=dup)
    results={}
    for arm,zs in preds.items():
        dump(str(arm),pred=zs)
        counts=[]
        for i,z in enumerate(zs):
            h,d=assign(z,i)
            ref=preds['full'][i]
            old,_=assign(ref,i)
            strong={t for k,t in old.items() if ref[k,0]>=.5}
            counts.append([len(pairs(z,i)),len(d),sum(z[k,0]<.5 for k in d),len(strong),len(strong&set(h.values())),sum(objects(i)[2][j]<1024 for j in pairs(z,i))])
        results[arm]=[total(counts),score(zs,None)]
    return results


if __name__=='__main__':
    run(test)
