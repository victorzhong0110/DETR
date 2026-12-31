"""Field of view × pixel scale. Fixed fully contained targets, no crop selection by predictions."""
from p_eval import *
from torchvision.transforms.functional import resize as resize_tensor
torch.set_num_threads(4)
net=model()
data=[]
offset=64 if cfg['protocol']=='P12B' else 0
n=128 if offset else 64
if offset:assert [r['id'] for r in rows]==json.load(open(P['split']))[256:512]
with torch.inference_mode():
    for i,r in enumerate(rows[offset:offset+n],start=offset):
        x=prep(Image.open(P['images']/r['file_name']).convert('RGB'))
        h,w=x.shape[-2:]
        b,y,area=objects(r)
        scale=np.array([r['width']/w,r['height']/h]*2)
        candidates=[]
        hh,ww=round(h*5/9),round(w*5/9)
        for l in [0,w-ww]:
            for t in [0,h-hh]:
                inside=set(np.flatnonzero(((b[:,:2]>=[l,t]*scale[:2])&(b[:,2:]<=[l+ww,t+hh]*scale[:2])).all(1)))
                candidates.append((len(inside),l,t,inside))
        _,l,t,inside=max(candidates,key=lambda u:u[0])
        v=[len(inside)]
        low=resize_tensor(x,[hh,ww],antialias=True)
        for tag,u,is_crop in [('wholeHigh',x,False),('wholeLow',low,False),('cropHigh',x,True),('cropLow',low,True)]:
            height,width=u.shape[-2:]
            x0,y0,x1,y1=0,0,width,height
            if is_crop:
                x0,y0,x1,y1=[round(p) for p in (l*width/w,t*height/h,(l+ww)*width/w,(t+hh)*height/h)]
                u=u[:,y0:y1,x0:x1]
            if tag=='wholeHigh':z=full(i,r)[-1]
            else:
                pred=net([u])
                z=decode(pred['pred_logits'][0],pred['pred_boxes'][0],torch.tensor([x1-x0,y1-y0]*2)).numpy()
                z[:,2:]=(z[:,2:]+[x0,y0]*2)*np.array([r['width']/width,r['height']/height]*2)
            hits=[len(inside&set(match(z,b,y,s))) for s in [.5,.75]]
            emit('crop',arm=tag,step=i,image=r['id'],xyxy=[x0,y0,x1,y1],size=[width,height],inside=sorted(inside),pred=z,hits=hits)
            v.extend(hits)
        data.append(v)
w=draw(len(data))
a=np.array(data)
s=w@a
result={}
for key,v in [('wholePixel',s[:,1:3]-s[:,3:5]),('cropPixel',s[:,5:7]-s[:,7:9]),('highFOV',s[:,1:3]-s[:,5:7]),('lowFOV',s[:,3:5]-s[:,7:9])]:
    result[key]=[v[0],ci(v[1:])]
report(dict(strictEvents=[np.count_nonzero(a[:,k]!=a[:,j]) for k,j in [(2,4),(6,8),(2,6),(4,8)]],total=s[0],contrasts=result,events=[np.count_nonzero(a[:,k]!=a[:,j]) for k,j in [(1,3),(5,7),(1,5),(3,7)]]))
