from pathlib import Path
from cases import cases
import random,json
def geometry():
 a=cases()
 r=random.Random(106033)
 for d in (2,3,4):
  for i in range(4):
   w=[r.uniform(.8,1.4) for _ in range(d)]
   a.append(dict(dim=d,name=f'h{d}{i}',compact=False,w=[3*v/sum(w) for v in w]))
 return a
def cloud(r,d,center):
 z=[]
 for _ in range(7):
  strength=r.random()
  dx=r.randint(-5,5)
  offset=sum(abs(r.randint(-5,5))*6**i for i in range(d-1))
  z.append([strength,center+dx,offset,r.randint(0,10)])
 return z
if __name__=='__main__':
 r=random.Random(106034)
 out={};lines=[]
 for g in geometry():
  k,d=g['name'],g['dim']
  ls=[]
  for i in range(64):
   x=r.randint(-50,50)
   ls.append(dict(center=x,atoms=cloud(r,d,x)))
  out[k]=ls
  coords={(o,x) for q in ls for _,x,o,j in q['atoms']}
  coords.update((o,x) for o in (0,1) for x in [-50,0,50])
  if k.startswith('t'):
   from itertools import product
   coords.update((sum(j*6**p for p,j in enumerate(b)),x) for b in product((0,1),repeat=d-1) for x in [35,37,42])
  lines.append(' '.join(map(str,[k,d,int(g['compact']),*g['w'],len(coords)])))
  lines.extend(f'{o} {x}' for o,x in sorted(coords))
 Path('clouds.json').write_text(json.dumps(out,indent=None,separators=(',',':'))+'\n')
 Path('rays.txt').write_text('\n'.join(lines)+'\n')
