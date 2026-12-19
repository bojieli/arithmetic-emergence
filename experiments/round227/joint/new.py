import math,json,subprocess as sp,random,sys,concurrent.futures as cf
from pathlib import Path
rng=random.Random(887031)
specs=[(r,W,b) for W in (14,16,18,20,24,26,28,30) for r in (1,2,3,4,6,12) for b in range(2)]
rng.shuffle(specs)
key=[]
for i,(r,W,b) in enumerate(specs):
 m=rng.choice(range(r,13,r));q=m//r*rng.choice([x for x in range(r)if math.gcd(x,r)==1]);g=0 if i%5==0 else rng.uniform(.01,.06)
 key.append((m,q,W,b,g))
def acquire(x):
 return list(map(float,sp.check_output([sys.argv[1]],input=' '.join(map(str,x))+'\n',text=True).split()))
with cf.ThreadPoolExecutor(3)as pool:
 with open('fresh.jsonl','w')as f:
  for line in pool.map(acquire,key):
   assert len(line)==244
   print(json.dumps(line),file=f,flush=True)
Path('new-key.json').write_text(json.dumps(key))
