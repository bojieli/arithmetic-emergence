"""Independent expansions on full 3D vertices, reaching four steps deep."""
from decimal import Decimal as D,getcontext
from math import gcd
from collections import defaultdict
import json
getcontext().prec=65
p=20890894205034952;den=64*10**17;q=den+63*p
k=D(p)/den;J=D(q)/den
g1=1+D('.04')*(D('.2')*D('84.79318771573914').ln()-D('.8'))
g=[1,g1,g1,1]
def vertex(m,twist):
 v={(0,0,0,0):1}
 moments=[1]
 for j in range(1,5):
  w=defaultdict(int)
  for (x,y,u,z),value in v.items():
   for s,c in ((1,p),(-1,p),(5,q),(-5,q)):
    mass=value*c
    w[(x+s)%60,y,u,z]+=mass
    w[x,(y+s)%60,u,(z+s*x*twist)%m]+=mass
    w[x,y,(u+s)%60,z]+=mass
  v=w
  moments.extend([0,sum(a*a for a in w.values())])
 return moments
def history(m,half):
 u=[D(1)]+[D(0)]*8;P=[D(0)]*9;out=[D(1)]
 M=[D(x)/den**j for j,x in enumerate(m)]
 for n in range(8):
  h=D('.04')*g[n%4]**2*(D('.5') if half and not n else 1)
  for j in range(9):P[j]+=h*((u[j-1] if j else 0)-6*(k+J)*u[j])
  for j in range(9):u[j]+=P[j]/(g[n%4]*g[(n+1)%4])
  out.append(sum(a*b for a,b in zip(u,M)))
 return out
from inspect_results import orders,select
reference={}
cnt=0
for r in orders:
 base=vertex(r,1)
 cases=[(r,1),(2*r,2),(60,60//r),(r,r-1)]
 if r==3:cases.append((9,3))
 for m,q0 in cases:
  assert m//gcd(m,q0)==r and base==vertex(m,q0)
  cnt+=1
 for half in (0,1):reference[half,r]=history(base,half)
events=json.load(open('paths.json'))
for a,b,t,gap in events:
 for half in (0,1):
  x=reference[half,a];y=reference[half,b]
  assert x[:t]==y[:t] and abs(float(x[t]-y[t])/gap*(2 if half else 1)-1)<1e-12
err=max(abs(float(a)-b) for h in (0,1) for w,r,u in select([60],half=h) for a,b in zip(reference[h,r],u))
print('vertex cases',cnt,'max absolute spectral discrepancy through 8',err)
assert err<5e-13
for h in (0,1):
 for t in (4,8):
  values=[(max(abs(a-b) for a,b in zip(reference[h,r][:t+1],reference[h,s][:t+1]))/2,r,s) for r in orders for s in orders if s>r]
  print('half',h,'ticks',t,'exact-path worst half gap',min(values))
