from pathlib import Path
from collections import defaultdict
from math import factorial
import json
def adj(q,p):
 x,y,w,z=q
 return [(x+1,y,w,z),(x-1,y,w,z),(x,y+1,w,(z+x)%p),(x,y-1,w,(z-x)%p),(x,y,w+1,z),(x,y,w-1,z)]
def series(p):
 o=(0,)*4;u={o:1};a=[1]
 for n in range(1,17):
    b=defaultdict(int)
    for x,c in u.items():
        b[x]+=(8 if n%2 else 6)*c
        for y in adj(x,p):
            if sum(map(abs,y[:3]))<=16-n:b[y]-=c
    a.append(b[o]);u=b
 return a
ref=series(257)
rows=[]
for p in (10,11,12,13,14,15,16):
 a=series(p)
 d=next(i for i,(x,y) in enumerate(zip(a,ref)) if x!=y)
 assert d==2*__import__('math').ceil(2*p**.5)
 rows.append(dict(p=p,n=d,count=a[d]-ref[d],coefficient=(-1)**(d//2)*(a[d]-ref[d])/factorial(d),derivatives=a))
 print(p,d,rows[-1]['count'],rows[-1]['coefficient'])
Path('results.json').write_text(json.dumps(dict(reference=ref,rows=rows),indent=2)+'\n')
