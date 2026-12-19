from collections import defaultdict
from fractions import Fraction as F
from itertools import product
def rank(rows):
 basis={}
 for row in rows:
  v=list(map(F,row))
  for i in sorted(basis):
   k=v[i]
   if k:v=[a-k*b for a,b in zip(v,basis[i])]
  if any(v):
   j=next(i for i,e in enumerate(v) if e)
   basis[j]=[a/v[j] for a in v]
 return len(basis)
def step(g,a,s):
 x,y,w,z=g
 return x+s*(a==0),y+s*(a==1),w+s*(a==2),(z+x*s*(a==1))%5
points={(0,0,0,0)}
for R in range(1,9):
 points|={step(g,a,s) for g in points for a in range(3) for s in (-1,1)}
 for tilt in (None,0,1,2):
  group=defaultdict(list)
  for x,y,w,z in sorted(points):
   key=(x%5,y%5,w%5,z) if tilt==None else (x%5,y%5,(z-tilt*w)%5)
   group[key].append((1,x,y,w,x*x,y*y,w*w,x*y,x*w,y*w))
  counts=[]
  for trivial in (True,False):
   records=[]
   for key,pts in group.items():
    if (not any(key))!=trivial:continue
    n=rank(pts)-rank([p[:4] for p in pts])
    if n:records.append((key,n))
   counts.append((len(records),sum(n for k,n in records),records[:1]))
  print(R,tilt,len(points),counts)
