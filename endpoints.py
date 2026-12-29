from screen import *
torch.set_num_threads(1)
result={}
if mode=='commonCurve':
 gt=COCO(str(P['subset']));rows=gt.dataset['images'][512:544]
 for arm in ['c5','dec2','enc0','drop']:
  steps=[0,5,11,21,32]
  orig=json.load(open(P[arm]/'summary.json'))
  ap=[orig[str(j)]['AP'] for j in steps[:-1]]
  z=torch.tensor(unpack(P[arm]/'probe32')['z'][:32])
  val=evaluate(rows,z,gt);ap.append(val['AP'])
  emit('endpoint',arm=arm,steps=steps,ap=ap,metrics=val)
  result[arm]=dict(AP=ap,area=float(np.trapezoid(ap,steps)/32))
else:
 for arm,d in P.items():
  ev=[x for f in d.glob('events*') for x in map(json.loads,f.open()) if x['phase']=='match']
  assert len(ev)==128 and len(set(x['image'] for x in ev))==128
  norms=[];flips=total=rejected=0
  for x in ev:
   sm=np.asarray(x['small'],bool)
   if not sm.any():continue
   norms.append(x['smallNorm']);total+=int(sm.sum());rejected+=int((sm&~np.asarray(x['accepted'],bool)).sum());flips+=int((sm&(np.asarray(x['slots'])!=x['baseline'])).sum())
   emit('image',arm=arm,index=x['image'],norm=x['smallNorm'])
  result[arm]=dict(images=len(norms),small=total,changed=flips,rejected=rejected,mean=np.mean(norms),median=np.median(norms))
save(result)
