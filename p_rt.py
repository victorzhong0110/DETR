"""RT-DETR candidate cap, using the original weights and N28 frequency counts."""
from p_eval import *
from transformers import RTDetrForObjectDetection
from torchvision.transforms.functional import to_tensor

torch.set_num_threads(4)
rt=RTDetrForObjectDetection.from_pretrained(str(P['rt']),local_files_only=True).eval()
labels=torch.tensor(sorted(c['id'] for c in gt.dataset['categories']))
assert len(labels)==rt.config.num_labels==80
prior=next(e for e in map(json.loads,P['freq'].open()) if e['phase']=='train')
freq=prior['counts']
assert prior['cut']==6061
low=np.array([freq[str(int(c))]<=6061 for c in labels])
groups=defaultdict(list)
details=[]
direct=[]
if cfg['protocol']=='P24':
    assert len(rows)==488 and [r['id'] for r in rows]==json.load(open(P['split']))[512:1000]
with torch.inference_mode():
    for i,r in enumerate(rows):
        im=Image.open(P['images']/r['file_name']).convert('RGB')
        inp=to_tensor(im.resize((640,640),Image.Resampling.BILINEAR))[None]
        v=rt(pixel_values=inp)
        logits=v.logits[0]
        boxes=v.pred_boxes[0]
        assert logits.shape==(300,80)
        s,k=logits.sigmoid().flatten().topk(300)
        z=torch.column_stack([s,labels[k%80],box_convert(boxes[k//80],'cxcywh','xyxy')*torch.tensor(im.size*2)]).numpy()
        pack('raw'+str(i),a=logits,b=boxes,k=k,z=z)
        b,y,area=objects(r)
        tail={j for j,c in enumerate(y) if freq[str(c)]<=6061}
        first=list(np.unique(z[:,1],return_index=True)[1])
        slots=sorted((first+[j for j in range(300) if j not in first])[:100])
        hits=[]
        for name,a in [('all',z),('base',z[:100]),('floor',z[slots])]:
            groups[name].append(a)
            hits.append(set(match(a,b,y)))
        fullset,base,new=hits
        lost=fullset-base
        details.append([len(fullset),len(fullset&tail),len(lost),len(lost&tail),len(base),len(new),len(new&tail)-len(base&tail),int(bool(lost))])
        if cfg['protocol']=='P24':
            eligible=(iou(z[:,2:],b)>=.5)&(z[:,1,None]==y)
            ranks=np.array([np.count_nonzero(z[:j+1,1]==c) for j,c in enumerate(z[:,1])])
            percat=z[ranks<=100]
            groups['class'].append(percat)
            cat=set(match(percat,b,y))
            audit=[]
            for j in sorted(lost&tail):
                first=np.flatnonzero(eligible[:,j]).min()
                audit.append([j,y[j],first+1,ranks[first],int(j in cat)])
            definite=sum(t[2]>100 and t[3]<=100 and t[4] for t in audit)
            direct.append([len(lost&tail),definite])
            emit('rank',step=i,image=r['id'],lost=audit,confirmed=definite)
        emit('allocation',step=i,image=r['id'],full=sorted(fullset),base=sorted(base),floor=sorted(new),tail=sorted(tail),slots=slots,counts=details[-1])
torch.set_num_threads(1)
ans={}
for name,zs in groups.items():
    metrics,ev=score(zs,name)
    pr=ev.eval['precision'][:,:,:,0,-1]
    assert ev.params.catIds==labels.tolist()
    for flag,mask in [('low',low),('high',~low)]:
        a=pr[:,:,mask]
        metrics[flag]=100*a[a>=0].mean()
    ans[name]=metrics
w=draw(len(rows))
b=w@np.array(details)
valid=b[b[:,2]>0]
extra={}
if cfg['protocol']=='P24':
    assert abs(ans['all']['AP']-ans['class']['AP'])<1e-6
    a=np.array(direct)
    old=np.array([e['counts'] for f in sorted(P['prior'].glob('events-*.jsonl')) for e in map(json.loads,f.open()) if e['phase']=='rank'])
    assert len(old)==256 and (old[:,1]==old[:,3]).all()
    for key,values in [('E',old[:,[1,4]]),('H',a),('pooled',np.vstack([old[:,[1,4]],a]))]:
        x=draw(len(values),key)@values
        y=x[1:][x[1:,0]>0]
        extra[key]=dict(total=x[0],images=np.count_nonzero(values,axis=0),interval=ci(y[:,1]/y[:,0]))
report(dict(extra=extra,cut=6061,metrics=ans,counts=b[0],valid=len(valid)-1,share=ci(valid[1:,3]/valid[1:,2]-valid[1:,1]/valid[1:,0]),tailNet=ci(b[1:,6]),net=ci(b[1:,5]-b[1:,4])))
