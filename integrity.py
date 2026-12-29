from screen import *
torch.set_num_threads(1)
gt=COCO(str(P['subset']))
rows=gt.dataset['images'][:128]+gt.dataset['images'][512:]
assert len(rows)==len(set(r['id'] for r in rows))==256
labels=torch.tensor(sorted(gt.cats))
for name,phase,folder in [('source','features','features'),('rt','rt','rth')]:
 ev=[x for f in sorted(P[name].glob('events*.jsonl')) for x in map(json.loads,f.open()) if x['phase']==phase and x.get('group','train')=='train']
 assert len(ev)==256
 zs=[]
 for i,(r,e) in enumerate(zip(rows,ev)):
  assert e['image']==r['id'] and e['step']==i
  path=P[folder]/(('train' if name=='rt' else '')+str(i)+'.npz')
  sha=hashlib.sha256(path.read_bytes()).hexdigest()
  assert sha==e.get('sha256',e.get('digest'))
  wh=torch.tensor([r['width'],r['height']]*2)
  t=np.load(path);a,b=[torch.tensor(t[k]) for k in ('a','b')]
  if i%32==0:ref=unpack(P[name]/(('train' if name=='rt' else 'cache')+str(i//32)))
  if name=='source':
   z=decode(a[-1],b[-1],wh)
   assert np.array_equal(decode(a[0],b[0],wh).numpy(),ref['third'][i%32])
  else:
   s,k=a.sigmoid().flatten().topk(300)
   z=torch.column_stack([s,labels[k%80],box_convert(b[k//80],'cxcywh','xyxy')*wh])
  err=float(np.abs(z.numpy()-ref['z'][i%32]).max())
  emit('alignment',step=i,model=name,image=r['id'],digest=sha,max_error=err)
  assert err==0
  if i>=128:zs.append(z)
 val=evaluate(rows[128:],zs,gt)
 target=json.load(open(P['expected'] if name=='rt' else P[name]/'summary.json'))
 emit('score',model=name,actual=val,expected=target)
 assert val==target
save(dict(checked_per_model=len(rows),unique_P=len(zs)))
