from resolve_detail import *


def N16():
    freq=Counter(a['category_id'] for _,ann in database() for a in ann)
    cut=np.median([freq[c] for c in sorted({a['category_id'] for _,ann in dev() for a in ann})])
    a=rt()
    rows=[]
    for i,z in enumerate(a):
        _,y,_=objects(i)
        base=set(pairs(z[:100],i))
        full=set(pairs(z,i))
        lost=full-base
        first=list(np.unique(z[:,1],return_index=True)[1])
        idx=sorted((first+[k for k in range(len(z)) if k not in first])[:100])
        new=set(pairs(z[idx],i))
        tail={j for j,c in enumerate(y) if freq[c]<=cut}
        rows.append([len(base),len(full),len(new),len(lost&new),len(lost&new&tail),len(base-new),len((new-base)&tail),len((base-new)&tail)])
        emit('allocation',step=i,indices=idx,lost=sorted(lost),rescued=sorted(new&lost),cost=sorted(base-new))
    assert list(total(rows)[:2])==[389,397]
    b=boot(rows)
    return [total(rows),ci(b[:,2]-b[:,0]),ci(b[:,6]-b[:,7])]


def N17():
    # Each allocation uses the original decoded predictions. Only ordinary GT is transformed.
    arm=plan['factor']
    rows=[]
    prior=dev()
    for i,(r,ann) in enumerate(prior):
        b,_,_=objects(i)
        d=(b[:,2:]-b[:,:2])*(arm-1)/2
        g=b+np.c_[-d,d]
        if plan['clip']:
            g=np.clip(g,0,[r['width'],r['height']]*2)
        for a,box in zip(ann,g):
            a['bbox']=[*box[:2],*(box[2:]-box[:2])]
        z=dec(layers(i)[-1],r)
        rows.append(z)
        emit('boxes',step=i,gt=g)
    assert len(rows)==256
    return score(rows,'changed')


def N18():
    from scipy.stats import spearmanr
    # Preserve paired order. Exclude warmups.
    import time,torch,argparse
    from main import get_args_parser
    from models import build_model,backbone
    from datasets.coco import make_coco_transforms
    from datasets.transforms import resize
    from util.misc import nested_tensor_from_tensor_list
    from PIL import Image
    torch.set_num_threads(3)
    torch.manual_seed(42)
    backbone.is_main_process=lambda:False
    net=build_model(get_args_parser().parse_args(['--device','cpu']))[0]
    with torch.serialization.safe_globals([argparse.Namespace]):
        net.load_state_dict(torch.load(plan['inputs']['weights'],map_location='cpu',weights_only=True)['model'])
    net.eval()
    tr=net.transformer
    q=net.query_embed.weight[:,None]
    prep=make_coco_transforms('val').transforms[-1]
    clock=time.perf_counter_ns
    @torch.inference_mode()
    def measure(im,s,m):
        t=clock()
        x=prep(resize(im,None,s,m)[0],None)[0]
        a=clock()
        feats,pos=net.backbone(nested_tensor_from_tensor_list([x]))
        src,mask=feats[-1].decompose()
        p=pos[-1].flatten(2).permute(2,0,1)
        v=net.input_proj(src).flatten(2).permute(2,0,1)
        b=clock()
        mem=tr.encoder(v,src_key_padding_mask=mask.flatten(1),pos=p)
        c=clock()
        u=tr.decoder(torch.zeros_like(q),mem,memory_key_padding_mask=mask.flatten(1),pos=p,query_pos=q)[-1,:,0]
        z=dec(torch.cat([net.class_embed(u),net.bbox_embed(u).sigmoid()],-1).numpy(),dict(width=im.width,height=im.height))
        return np.array([a-t,b-a,c-b,clock()-c,len(p)**2]),z
    rows=[]
    if mode in ('N39','N39R'):
        previous={}
        if mode=='N39R':
            import signal
            signal.alarm(360)
            path=Path(plan['inputs']['prior'])
            for file in sorted(path.glob('events-*.jsonl')):
                for e in map(json.loads,file.open()):
                    if e['phase']=='trial' and e['step']>=0:
                        previous[e['image'],e['step']]=e
        ids=sorted(range(32),key=lambda j:dev()[j][0]['width']/dev()[j][0]['height'])
        table=[]
        for i in [ids[j] for j in [0,15,31]]:
            r=dev()[i][0]
            t=clock()
            im=Image.open(Path(plan['inputs']['images'])/r['file_name']).convert('RGB')
            emit('decode',image=r['id'],elapsed=clock()-t,size=im.size)
            w,h=im.size
            iw,ih=round(5*w/9),round(5*h/9)
            ref=dec(layers(i)[-1],r)[:,1]
            trials=[]
            missing=any((r['id'],j) not in previous for j in range(10))
            for rep in range(-1,10):
                if rep<0 and not missing:continue
                if (r['id'],rep) in previous:
                    old=previous[r['id'],rep]
                    with np.load(io.BytesIO(base64.b64decode((path/f'i{i}r{rep}.b64').read_bytes()))) as saved:
                        assert np.array_equal(saved['full'][:,1],ref) and saved['both'].shape==(200,6)
                    f=np.array(old['full'])
                    crop=np.add(old['low'],old['window'])
                    emit('retained',image=r['id'],step=rep)
                    trials.append([crop[4]/f[4],crop[2]/f[2],sum(crop[1:4])/sum(f[1:4]),(sum(crop[:4])+old['select']+old['merge'])/sum(f[:4])])
                    continue
                for arm in (['full','crop'] if rep%2 else ['crop','full']):
                    if arm=='full':
                        f,pred=measure(im,800,1333)
                    else:
                        a,z=measure(im,480,800)
                        start=clock()
                        cx,cy=((z[:,2:4]+z[:,4:])/2).T
                        corners=[(x,y) for y in [0,h-ih] for x in [0,w-iw]]
                        counts=[int(((cx>=x)&(cx<x+iw)&(cy>=y)&(cy<y+ih)&(z[:,0]>=.1)).sum()) for x,y in corners]
                        x,y=corners[max([(r['id']+j)%4 for j in range(4)],key=lambda k:counts[k])]
                        cut=im.crop((x,y,x+iw,y+ih))
                        select=clock()-start
                        b,window=measure(cut,640,1067)
                        start=clock()
                        window[:,2:]+=[x,y,x,y]
                        both=np.concatenate([z,window])
                        merge=clock()-start
                assert np.array_equal(pred[:,1],ref)
                emit('trial',step=rep,image=r['id'],full=f,low=a,window=b,select=select,merge=merge)
                dump(f'i{i}r{rep}',full=pred,both=both)
                crop=a+b
                if rep>=0:trials.append([crop[4]/f[4],crop[2]/f[2],sum(crop[1:4])/sum(f[1:4]),(sum(crop[:4])+select+merge)/sum(f[:4])])
            table.append([i,w/h,np.median(trials[::2],0),np.median(trials[1::2],0)])
        return table
    for i in [-1,*range(16)]:
        r=dev()[max(i,0)][0]
        im=Image.open(Path(plan['inputs']['images'])/r['file_name']).convert('RGB')
        w,h=im.size
        iw,ih=round(5*w/9),round(5*h/9)
        for arm in (['full','crop'] if i%2 else ['crop','full']):
            if arm=='full':
                f,z=measure(im,800,1333)
                assert np.array_equal(z[:,1],dec(layers(max(i,0))[-1],r)[:,1])
            else:
                a,z=measure(im,480,800)
                cx,cy=((z[:,2:4]+z[:,4:])/2).T
                corners=[(x,y) for y in [0,h-ih] for x in [0,w-iw]]
                counts=[int(((cx>=x)&(cx<x+iw)&(cy>=y)&(cy<y+ih)&(z[:,0]>=.1)).sum()) for x,y in corners]
                x,y=corners[max([(r['id']+j)%4 for j in range(4)],key=lambda k:counts[k])]
                b,_=measure(im.crop((x,y,x+iw,y+ih)),640,1067)
                crop=a+b
        emit('time',step=i,full=f,crop=crop,low=a,window=b)
        if i>=0:rows.append(crop/f)
    x=np.array(rows)
    return [np.median(x,0),[spearmanr(g[:,2],g[:,4]).statistic for g in (x[::2],x[1::2])]]


def N14():
    import torch,argparse
    from main import get_args_parser
    from models import build_model,backbone
    from datasets.coco import make_coco_transforms
    from util.misc import nested_tensor_from_tensor_list
    from PIL import Image
    torch.set_num_threads(4)
    torch.manual_seed(42)
    backbone.is_main_process=lambda:False
    net=build_model(get_args_parser().parse_args(['--device','cpu']))[0]
    with torch.serialization.safe_globals([argparse.Namespace]):
        net.load_state_dict(torch.load(plan['inputs']['weights'],map_location='cpu',weights_only=True)['model'])
    net.eval().requires_grad_(False)
    tr=net.transformer
    q=net.query_embed.weight[:,None]
    prep=make_coco_transforms('val')
    mid=[]
    net.backbone[0].body.layer3.register_forward_hook(lambda m,a,z:mid.append(z))
    accum=defaultdict(list)
    outputs=defaultdict(list)
    for i,(r,_) in enumerate(dev()[:32]):
        im,_=prep(Image.open(Path(plan['inputs']['images'])/r['file_name']).convert('RGB'),None)
        feats,pos=net.backbone(nested_tensor_from_tensor_list([im]))
        src,mask=feats[-1].decompose()
        p=pos[-1].flatten(2).permute(2,0,1)
        v=net.input_proj(src).flatten(2).permute(2,0,1)
        mem=tr.encoder(v,src_key_padding_mask=mask.flatten(1),pos=p)
        def pool(x):
            z=torch.nn.functional.adaptive_avg_pool2d(x,src.shape[-2:])
            return z.reshape(256,-1,len(v)).mean(1).T.contiguous()
        c4=pool(mid.pop())
        x=dict(local=v[:,0],c4=c4,c5=pool(src),shift=c4.roll(len(v)//2,0))
        x['context']=x['local']+x['local'].mean(0)
        if i<8:
            for k,a in dict(**x,target=mem[:,0]).items():
                accum[k].append(a)
            continue
        if i==8:
            train={k:torch.cat(a) for k,a in accum.items()}
            beta={}
            y=train['target']
            for k in x:
                a=train[k]
                u=a-a.mean(0)
                gram=u.T@u
                beta[k]=torch.linalg.solve(gram+.01*gram.diag().mean()*torch.eye(256),u.T@(y-y.mean(0)))
                dump(k,coef=beta[k].numpy(),center=a.mean(0).numpy(),target=y.mean(0).numpy())
        pred={k:(a-train[k].mean(0))@beta[k]+y.mean(0) for k,a in x.items()}
        arms=dict(raw=v,full=mem,local=pred['local'][:,None],context=pred['context'][:,None])
        for k in ['c4','c5','shift']:
            delta=pred[k][:,None]-pred['local'][:,None]
            arms[k]=arms['local']+.1*arms['local'].norm()*delta/delta.norm()
        for k,a in arms.items():
            u=tr.decoder(torch.zeros_like(q),a,memory_key_padding_mask=mask.flatten(1),pos=p,query_pos=q)[-1,:,0]
            z=dec(torch.cat([net.class_embed(u),net.bbox_embed(u).sigmoid()],-1).numpy(),r)
            if k=='full':assert np.array_equal(z[:,1],dec(layers(i)[-1],r)[:,1])
            hit=pairs(z,i)
            outputs[k].append([len(hit),len(pairs(z,i,.75)),sum(objects(i)[2][j]<1024 for j in hit)])
            emit('probe',step=i,arm=k,error=float((mem-a).square().mean()),prediction=z,counts=outputs[k][-1])
    return {k:[total(v),np.quantile(boot(np.subtract(v,outputs['raw' if k in ('context','local') else 'local']),k),[.025,.975],axis=0)] for k,v in outputs.items()}


if __name__=='__main__':
    run(N18 if mode.startswith('N39') else N17 if mode.startswith('N17') else globals()[mode])
