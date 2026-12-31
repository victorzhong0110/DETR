from screen import *
torch.set_num_threads(3)
rows=json.load(open(P['ids']))[:64]
gt=COCO(str(P['ann']));net=model()
rng=np.random.default_rng(42)
def view(im,s,m,x=0,y=0):
 a=prep(im,s,m);b=net([a])
 z=decode(b['pred_logits'][0],b['pred_boxes'][0],torch.tensor(list(im.size)*2))
 z[:,2:]+=torch.tensor([x,y]*2)
 return z,a.shape[1]*a.shape[2]
def run(r,arm):
 start=time.perf_counter_ns()
 im=Image.open(P['pics']/r['file_name']).convert('RGB');w,h=im.size
 win=None
 if arm=='full':z,n=view(im,800,1333)
 else:
  z,n=view(im,480,800);iw,ih=round(5*w/9),round(5*h/9)
  cx,cy=((z[:,2:4]+z[:,4:])/2).T
  corners=[(x,y) for y in [0,h-ih] for x in [0,w-iw]]
  counts=[int(((cx>=x)&(cx<x+iw)&(cy>=y)&(cy<y+ih)&(z[:,0]>=.1)).sum()) for x,y in corners]
  x,y=corners[max([(r['id']+i)%4 for i in range(4)],key=lambda k:counts[k])]
  win=[x,y,x+iw,y+ih];u,q=view(im.crop(win),640,1067,x,y);n+=q;z=torch.cat((z,u))
 k=batched_nms(z[:,2:]+max(w,h),z[:,0],z[:,1].long(),.7)[:100]
 result=z[k];elapsed=time.perf_counter_ns()-start
 return result,z,k,n,win,elapsed
answers={};times={};pixels={}
with torch.no_grad():
 for j,r in enumerate([rows[0]]+rows):
  for a in rng.permutation(['full','crop']).tolist():
   res,z,k,n,win,t=run(r,a)
   pack(a+str(j),raw=z,indices=k)
   cut=[]
   if win:
    x,y,u,v=win
    for g in gt.imgToAnns[r['id']]:
     if g['iscrowd'] or g['area']<=0:continue
     l,b,w,h=g['bbox'];area=max(0,min(u,l+w)-max(x,l))*max(0,min(v,b+h)-max(y,b))
     if 0<area<w*h-1e-6:cut.append(g['id'])
   emit('timing',step=j,image=r['id'],arm=a,ns=t,pixels=n,window=win,truncated=cut,warmup=j==0)
   if j:
    answers.setdefault(a,[]).append(res);times.setdefault(a,[]).append(t);pixels.setdefault(a,[]).append(n)
result={}
for a,zs in answers.items():
 result[a]=dict(metrics=evaluate(rows,zs,gt),medianMs=np.median(times[a])/1e6,meanPixels=np.mean(pixels[a]))
ratios=np.array(times['crop'])/np.array(times['full'])
result['pairedRatio']=np.quantile(ratios,[.25,.5,.75]).tolist()
save(result)
