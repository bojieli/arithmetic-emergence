from analyze import *
levels=(10,20,40,80,160)
data={d:{w:study(d,w) for w in (2,3,4)} for d in levels}
deltas={}
for d in levels[1:]:
 row={}
 for w in (2,3,4):
  v=data[d][w]
  scale=abs(v['feedback']['delay'])+abs(v['saturation']['delay'])
  row[w]={}
  for k in ('feedback','saturation','base','tanh'):
   old=data[d//2][w][k]['delay']
   new=v[k]['delay']
   row[w][k]=dict(relative=old/new-1,component_scale=abs(old-new)/scale)
 deltas[d]=row
print(deltas[160])
comp=compare(data[160][3])
Path('final.json').write_text(json.dumps(dict(records=data,deltas=deltas,comparison=comp),indent=1))
