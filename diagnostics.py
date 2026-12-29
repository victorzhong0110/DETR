from screen import *
import copy
torch.set_num_threads(1)
gt=COCO(str(P['ann']));rows=json.load(open(P['ids']))[:64]
raw=torch.tensor(unpack(P['ref']/'orig')['z'])
zs=[]
if mode=='coarse':
 names=sorted(set(c['supercategory'] for c in gt.cats.values()))
 mapping={k:1+names.index(v['supercategory']) for k,v in gt.cats.items()}
 gt.dataset['categories']=[dict(id=i+1,name=name) for i,name in enumerate(names)]
 for a in gt.dataset['annotations']:a['category_id']=mapping[a['category_id']]
 gt.createIndex()
 for i,z in enumerate(raw):
  z[:,1]=torch.tensor([mapping.get(int(k),1000) for k in z[:,1]])
  emit('taxonomy',step=i,image=rows[i]['id'],mapping=list(mapping.items()))
  zs.append(z)
else:
 for j,r in enumerate(rows):
  if j%16==0:views=torch.tensor(unpack(P['cache']/('views'+str(j//16)))['z'])
  a=views[j%16];w,h=r['width'],r['height']
  an=[u for u in gt.imgToAnns[r['id']] if not u['iscrowd'] and u['area']>0]
  g=box_convert(torch.tensor([u['bbox'] for u in an]).float().reshape(-1,4),'xywh','xyxy')
  y=torch.tensor([u['category_id'] for u in an]);options=[]
  for k in range(5):
   z=a[[0,k]].flatten(0,1) if k else a[0]
   keep=batched_nms(z[:,2:]+max(w,h),z[:,0],z[:,1].long(),.7)[:100]
   z=z[keep];iou=box_iou(z[:,2:],g);ok=(iou>=.5)&(z[:,1,None]==y)
   l,t=linear_sum_assignment(((101+iou)*ok).numpy(),maximize=True)
   options.append((int(ok[l,t].sum()),z))
   emit('option',step=j,k=k,keep=keep,hits=options[-1][0],matched=t[ok[l,t].numpy()])
  k=max([1+(r['id']+i)%4 for i in range(4)],key=lambda k:options[k][0])
  emit('oracle',step=j,image=r['id'],selected=k,gain=options[k][0]-options[0][0])
  zs.append(options[k][1])
pack('replay',z=torch.cat(zs),lengths=np.array(list(map(len,zs))))
save(evaluate(rows,zs,gt))
