import random
from pathlib import Path
rng=random.Random(871225)
def cases():
 for d in (2,3,4):
  eq=[3/d]*d
  yield d,0,eq
  for _ in range(4):
   w=[rng.uniform(.8,1.4) for j in range(d)]
   yield d,0,[3*x/sum(w) for x in w]
 for d in (3,4):yield d,1,[3/d]*d
 for d in (2,3,4):yield d,2,[3/d]*d
def manifest():
 ls=list(cases())
 random.Random(871227).shuffle(ls)
 return {f'r{i:02d}':dict(d=d,mode=m,weights=w) for i,(d,m,w) in enumerate(ls)}
if __name__=='__main__':
 lines=[' '.join(map(str,[k,r['d'],r['mode'],*r['weights']])) for k,r in manifest().items()]
 Path('requests.txt').write_text('\n'.join(lines)+'\n')
