import random,itertools,json
from collections import Counter
rng=random.Random(30102)
def inv(p):
 a=list(p)
 for i,v in enumerate(p):a[v]=i
 return tuple(a)
def then(p,q):return tuple(q[i] for i in p)
def chain(*P):
 a=P[0]
 for p in P[1:]:a=then(a,p)
 return a
def cycles(p):
 s=set(range(len(p)));c=[]
 while s:
  i=s.pop();k=1
  while p[i] in s:i=p[i];s.remove(i);k+=1
  c.append(k)
 return tuple(sorted(c))
def run(m,kind,q,noise):
 N=2*m
 I=tuple(range(m))
 def perm():return tuple(rng.sample(I,m))
 sites=list(range(N*N))
 def nb(x,i):return ((x//N+(1,0,-1,0)[i])%N)*N+(x%N+(0,1,0,-1)[i])%N
 frame=[perm() for _ in sites]
 E={}
 for s in sites:
  for i in (0,1):
   t=nb(s,i);x=s//N
   f=q*x if kind=='affine' else x%2
   move=perm() if kind=='random' else tuple((z+f*i)%m for z in I)
   E[s,i]=chain(inv(frame[s]),move,frame[t]);E[t,i+2]=inv(E[s,i])
 # The local fluctuation detector sees the norm of the difference of unit vectors.
 # Random relative gains are independent between receivers.
 F={};mistakes=0;scans=0
 for s in sites:
  gain=rng.uniform(.01,3)
  base=E[nb(s,0),2]
  F[s,0]=I
  for i in [1,2,3]:
   sender=E[nb(s,i),(i+2)%4];est=[]
   for a in sender:
    readings=[gain*((a!=b)+noise*rng.uniform(-1,1)) for b in base]
    est.append(min(I,key=readings.__getitem__))
   scans+=1
   if tuple(est)!=then(sender,inv(base)):mistakes+=1
   F[s,i]=tuple(est)
 if mistakes:return dict(m=m,kind=kind,q=q,noise=noise,mistakes=mistakes,scans=scans)
 # Inference only uses measured changes of basis through the midpoint.
 def move(s,i,j):
  y=nb(s,i)
  return then(F[y,(i+2)%4],inv(F[y,j]))
 def square(s,i):
  t=nb(nb(s,i),(i+1)%4)
  return then(move(s,i,(i+1)%4),move(t,(i+2)%4,(i+3)%4))
 corners=[[square(s,i)for i in range(4)]for s in sites]
 equal=all(len(set(p))==1 for p in corners)
 weak=len({cycles(p) for l in corners for p in l})==1
 failures=tests=0;unseen=[]
 for s in sites:
  powers=[I]
  for j in range(16):powers.append(then(powers[-1],corners[s][0]))
  for a,b in itertools.product(range(1,5),repeat=2):
   y=s;u=I
   for i in [0]*a+[1]*b+[2]*a+[3]*b:
    u=then(u,E[y,i]);y=nb(y,i)
   failures+=u!=powers[a*b];tests+=1
   if (a,b)==(2,1):unseen.append(u==I)
 assert equal==(kind=='affine')
 assert (failures==0)==equal
 if kind=='sign':assert weak and all(unseen)
 return dict(m=m,kind=kind,q=q,noise=noise,mistakes=0,scans=scans,equal=equal,weak=weak,failures=failures,tests=tests)
out=[]
for m in (5,9,15):
 for kind,q in [('affine',q) for q in range(m)]+[('random',0),('sign',1)]:
  for noise in (0,.4,.6):
   out.append(run(m,kind,q,noise))
for noise in (0,.4,.6):
 for kind in ('affine','random','sign'):
  rows=[r for r in out if r['noise']==noise and r['kind']==kind]
  print(noise,kind,len(rows),*[sum(r.get(k,0)for r in rows)for k in ('scans','mistakes','equal','weak','tests','failures')])
  if noise<.5:assert all(not r['mistakes']for r in rows)
with open('results.json','w')as f:json.dump(out,f,indent=1)
