from screen import *
torch.set_num_threads(1)
gt=COCO(str(P['ann']));rows=json.load(open(P['ids']))[:64]
def events(d,phase):
 return [e for f in sorted(d.glob('events*.jsonl')) for e in map(json.loads,f.open()) if e['phase']==phase]
raw=torch.tensor(unpack(P['prefix']/'orig')['z'])
choices={a:events(P[a],'budget') for a in ['denseK','permK']}
pred={a:torch.tensor(unpack(P[a]/'pred')['z']) for a in ['energy','random','oracle','top25','top75','distinct25','distinct75','strata50']}
summary={}
for j,r in enumerate(rows):
 an=[a for a in gt.imgToAnns[r['id']] if not a['iscrowd'] and a['area']>0]
 b=box_convert(torch.tensor([a['bbox'] for a in an]).float().reshape(-1,4),'xywh','xyxy')
 y=torch.tensor([a['category_id'] for a in an])
 size=(b[:,2:]-b[:,:2]).norm(dim=1);cent=(b[:,:2]+b[:,2:])/2
 dist=torch.cdist(cent,cent)/torch.maximum(size[:,None],size)
 dist[y[:,None]!=y]=99;dist.fill_diagonal_(99)
 near={tuple(sorted([k,int(t.argmin())])) for k,t in enumerate(dist) if t.min()<=1}
 def measure(z):
  io=box_iou(z[:,2:],b);ok=(io>=.5)&(z[:,1,None]==y)
  l,t=linear_sum_assignment(((101+io)*ok).numpy(),maximize=True)
  return {int(h) for q,h in zip(l,t) if ok[q,h]}
 base=measure(raw[j]);near=[pair for pair in near if set(pair)<=base]
 for a in list(pred)+list(choices):
  if a in choices:z=pred['top'+str(choices[a][j]['k'])][j]
  elif j<len(pred[a]):z=pred[a][j]
  else:continue
  hit=measure(z)
  row=[len(hit),len(near),sum(not set(p)<=hit for p in near),len(base-hit),len(hit-base),len(z)]
  emit('paired',step=j,image=r['id'],arm=a,counts=row,before=sorted(base),after=sorted(hit),pairs=sorted(near))
  summary.setdefault(a,[]).append(row)
res={}
for a,v in summary.items():
 counts=np.sum(v,0)
 assert counts[0]==json.load(open(P[a]/'summary.json'))['hits']
 assert counts[1]==(62 if len(v)==32 else 127)
 res[a]=counts.tolist()
save(res)
