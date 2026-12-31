"""Check external noncrowd object rows against the original D256 archive before use."""
from resolution_core import *
import csv, hashlib

def M09():
    path=Path(plan['inputs']['export'])
    assert hashlib.sha256(path.read_bytes()).hexdigest()==plan['sha256']
    images=json.loads((folder(4)/'images.json').read_bytes())
    assert len(images)==256
    original=events(14)
    dev={e['image'] for e in original}
    rows=defaultdict(dict)
    with path.open() as f:
        for x in csv.DictReader(f):
            im=int(x['image_id'])
            if im not in dev:continue
            k=int(x['annotation_id'])
            assert k not in rows[im]
            rows[im][k]=dict(id=k,category_id=int(x['category_id']),bbox=json.loads(x['coco_bbox']),
                area=float(x['coco_area']),width=int(x['width']),height=int(x['height']))
    saved=[];diff=[];hits=0
    for i,(e,r) in enumerate(zip(original,images,strict=True)):
        assert e['image']==r['id']
        d=rows[r['id']]
        missed=set(e['gt'])-set(d);extra=set(d)-set(e['gt'])
        emit('join',step=i,image=r['id'],missing=sorted(missed),extra=sorted(extra))
        if missed or extra:
            diff.append([i,len(missed),len(extra)]);continue
        a=[d[k] for k in e['gt']]
        assert all((q['width'],q['height'])==(r['width'],r['height']) for q in a)
        saved.append([r['id'],a])
        arr=np.load(folder(9 if i<8 else 10 if i<96 else 11 if i<176 else 12)/f'{i:03}.npy')
        s=np.asarray([r['width'],r['height']]*2)
        boxes=np.asarray([q['bbox'] for q in a],float).reshape(-1,4);boxes[:,2:]+=boxes[:,:2]
        y=np.array([q['category_id'] for q in a],int)
        for t,n in enumerate([32,33,34,35,36,14]):
            old=events(n)[i];z=arr[t]
            scores=softmax(z[:,:92],1)[:,:91]
            rank=np.argsort(-scores.max(1),kind='stable')
            assert old['image']==r['id'] and old['gt']==e['gt'] and old['kept_slots']==rank.tolist()
            io=ious(corners(z[:,92:].astype(float))*s,boxes.clip(0,s))
            for key,values in old['matches'].items():
                mask=(io>=float(key[-3:]))&(True if key.startswith('any') else scores.argmax(1)[:,None]==y)
                j,k=linear_sum_assignment(-((101+io)*mask)[rank])
                m={str(b):int(r1) for r1,b in zip(rank[j],k) if mask[r1,b]}
                if m!=values:diff.append([i,t,key,m,values])
                hits+=1
        emit('verify',step=i,checks=hits,differences=len(diff))
    emit('anomaly',rows=diff)
    assert not diff and hits==9216 and sum(len(a) for _,a in saved)==1861,(len(diff),diff[:2],hits)
    # Keep only the referenced public COCO fields for the development set.
    with (out/'verified.json').open('x') as f: json.dump(saved,f,separators=(',',':'))
    return dict(images=len(saved),objects=sum(len(a) for _,a in saved),matches=hits,disagreements=len(diff),crowd='unavailable')
if __name__=='__main__':run(M09)
