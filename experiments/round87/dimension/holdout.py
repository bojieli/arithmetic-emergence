import random
from cases import manifest
from pathlib import Path
def collection():
 tags=manifest()
 rng=random.Random(871228)
 new=[]
 for d in [2,3,4]:
  for _ in range(4):
   w=[rng.uniform(.8,1.4) for i in range(d)]
   new.append(dict(mode=0,d=d,weights=[3*x/sum(w) for x in w]))
 rng.shuffle(new)
 tags.update({f'h{i:02d}':v for i,v in enumerate(new)})
 return tags
if __name__=='__main__':
 lines=[' '.join(map(str,[k,r['d'],r['mode'],*r['weights']])) for k,r in collection().items()]
 Path('active-requests.txt').write_text('\n'.join(lines)+'\n')
