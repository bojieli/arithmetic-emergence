from collections import defaultdict,Counter
from math import log,fsum
from itertools import product
from random import Random
from pathlib import Path
import json
def F(x):return .004*x*log(max(x*x,1e-100))
def step(f,twist):
 y=defaultdict(float)
 for (a,b,c,r),v in f.items():
  for q,k in ((1,.01),(5,.04)):
   for d in (-q,q):
    y[a+d,b,c,r]+=k*v
    y[a,b+d,c,(r+a*d*twist)%5]+=k*v
    y[a,b,c+d,r]+=k*v
 return y
def update(prev,f,twist):
 y=step(f,twist)
 for k,t in f.items():y[k]+=1.66*t+F(t)
 for k,t in prev.items():y[k]-=t
 return y
def union(a,b):
 x=defaultdict(float,a)
 for i,v in b.items():x[i]+=v
 return x
def hostile(i):
 x,y,w,r=i
 if y==0 and w==4:return -(.0008+.01)/2
 if y==0 and w==-2:return -(.0001+.04)/2
 return -(.01+.0001*(2 if abs(y)==w==1 else 1))/2 if abs(y)+w==2 and w>=0 else 0.
rng=Random(4552)
randommap=defaultdict(lambda:rng.uniform(-2,2))
def pair(i):
 _,y,w,_=i
 return (-.006038936519917652 if abs(y)==w==1 else .008730696715672728) if abs(y)+w==2 and w>=0 else 0.
profiles={"pair":pair,'cancel':hostile,'high':lambda i:2.,'low':lambda i:-2.,'random':randommap.__getitem__}
Z=range(5);AB=range(-2,3)
bound=.008*.0001*log(1+(.01-.0008)/(2+.0008))
def evaluate(bg,twist):
 pooled=0;count=Counter();minpeak=1;maxwrong=maxpos=0;check=0
 for o in Z:
  As={(a,s):step(step({(o+a,0,0,s):1.},twist),twist) for a,s in product(AB,Z)}
  Bs={(b,k):step({(o+x,b,3-abs(b),k):1. for x in AB},twist) for b,k in product(AB,Z)}
  for s,b in product(Z,AB):
   winners=[]
   for a in (0,1,-1,2,-2):
    A=As[a,s];scores=[]
    for k in Z:
     B=Bs[b,k];common=A.keys()&B.keys()
     pol=[]
     for sign in [1,-1]:
      sites=defaultdict(float)
      for i in common:
       u=bg(i);x=A[i];y=sign*B[i]
       sites[i[:3]]+=fsum([F(u+x+y),-F(u+x),-F(u+y),F(u)])
      if b:pooled=max(pooled,abs(fsum(sites.values())))
      pol.append(max(map(abs,sites.values()),default=0.))
     maxpos=max(maxpos,pol[0])
     scores.append(max(pol))
    ranks=sorted(Z,key=lambda k:-scores[k])
    w=ranks[0]
    minpeak=min(minpeak,scores[w]);maxwrong=max(maxwrong,scores[ranks[1]])
    winners.append(w)
    count['correct' if (w-winners[0]-a*b)%5==0 else 'wrong']+=1
 assert minpeak>=bound and maxwrong==0
 return dict(hits=count,pooled_nonzero_max=pooled,margin=minpeak,off_target=maxwrong,positive_max=maxpos)
def direct(bg):
 # Construct a single finite-energy background for every trial, reverse twice, evolve joint and solo experiments.
 target={i:bg(i) for i in product(range(-2,7),AB,range(-2,5),Z) if bg(i)}
 u={k:-v for k,v in target.items()};old=update({},u,1)
 assert max(map(abs,update(old,u,1).values()))<1e-12
 def obs(a,b,k,sign):
  x=union(u,{(a,0,0,0):1.} if a!=9 else {})
  y=update(old,x,1)
  if b!=9:y=union(y,{(p,b,3-abs(b),k):sign for p in AB})
  f=update(y,update(x,y,1),1)
  return f
 # Independent direct trajectories on a subset including both collision multiplicities.
 err=0
 for a,b,k in [(1,1,1),(-1,2,3),(2,0,0),(1,1,0)]:
  if bg==pair and b==0:continue
  for sign in (1,-1) if bg==pair else (1,):
   f,g,h,j=[obs(m,n,k,sign) for m,n in [(a,b),(a,9),(9,b),(9,9)]]
   vals=[f[t]-g[t]-h[t]+j[t] for t in set(f)|set(g)|set(h)|set(j)]
   err=max(err,abs(fsum(vals)) if bg==pair else max(abs(f[t]-g[t]-h[t]+j[t]) for t in set(f)|set(g)|set(h)|set(j)))
 assert err<1e-12
 return err
out={n:evaluate(bg,1) for n,bg in profiles.items()}
out['flat']=evaluate(hostile,0);out['bound']=bound;out['full_cancel_error']=direct(hostile);out["direct_pair"]=direct(pair)
assert out['cancel']['positive_max']<1e-16
print(out)
Path('results.json').write_text(json.dumps(out,indent=2))
