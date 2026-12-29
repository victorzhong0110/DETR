from screen import *
torch.set_num_threads(1)
rows=json.load(open(P['ids']))[:64]
budget=[e for f in P['dense'].glob('events*') for e in map(json.loads,f.open()) if e['phase']=='budget']
assert len(budget)==64 and sum(e['k'] for e in budget)==3200
x={k:torch.tensor(unpack(P[str(k)]/'pred')['z']) for k in (25,75)}
zs=[]
for j,e in enumerate(budget):
 assert j==e['step'];z=x[e['k']][j];zs.append(z)
 emit('selected',step=j,image=rows[j]['id'],quota=len(z))
pack('pred',z=torch.cat(zs),lengths=np.array(list(map(len,zs))))
save(evaluate(rows,zs,COCO(str(P['ann']))))
