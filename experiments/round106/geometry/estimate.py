from analysis import *
from cases import cases
from origincases import cloud
from random import Random
coarse=read('heat.txt')
H=read('fine.txt')
rng=Random(106032)
rows=[]
for g in cases():
 k,d=g['name'],g['dim']
 target=d-int(g['compact'])
 u=H[k]
 h=hull(u)
 ok=[robust(h['sharp'],target,t) for t in [0,.001,.01,.05]]
 delta=max(abs(x/y-1) for a in u for x,y in zip(coarse[k][a],u[a]))
 z=pp(u[0,0])
 trials=[]
 if k.startswith('p'):
  for i in range(64):
   atoms=cloud(rng,d,0)
   v=weight(u,atoms)
   w=weight(u,[(.73*p,x,o,t+8) for p,x,o,t in atoms])
   t=pp(v);t.update(shift_error=raw(w)-raw(v))
   trials.append(t)
 row=dict(name=k,weights=g['w'],target=target,refinement=delta,positive=h,robust=ok,center=z,clouds=trials)
 rows.append(row)
 print(k,*[round(s,4) for s in h['sharp']],ok,sum(t['fit'][1]==target for t in trials))
signed={}
for k in ['p20','p21','p22','p23','p24','t2']:
 signed[k]=pp([a-b for a,b in zip(H[k][0,0],H[k][1,0])])
D=direct(H)
print('signed',signed['p20'])
print('worst direct',max(abs(e) for v in D for e in v['relative']))
print('refinement',max(r['refinement'] for r in rows))
print('minimum signal',min(min(y) for u in H.values() for y in u.values()))
Path('estimate.json').write_text(json.dumps(dict(graphs=rows,signed=signed,direct=D),indent=1,allow_nan=False)+'\n')
