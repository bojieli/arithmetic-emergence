from math import exp,cosh,fsum,log,log2,sqrt,log1p
from pathlib import Path
from statistics import median
import json
def read(name):
 out={}
 for line in Path(name).read_text().splitlines():
  k,o,x,*y=line.split()
  out.setdefault(k,{})[int(o),int(x)]=list(map(float,y))
 return out
def raw(y):return 1+2*log2((y[0]/y[1])**2*(y[-1]/y[1])) if min(y)>0 else None
def weight(rows,atoms):
 return [fsum(w*exp(-.08*j)*rows[o,x][i] for w,x,o,j in atoms) for i in range(len(rows[0,0]))]
def hull(rows):
 # For A=Y1/Y2, B=Y4/Y2, the upper hull is concave in A.
 v=sorted((a/b,c/b) for a,b,c in rows.values())
 lower=min(a*a*b for a,b in v)
 limitA=[min(a for a,b in v),max(a for a,b in v)]
 limitB=[min(b for a,b in v),max(b for a,b in v)]
 def f(x):return 1+2*log2(x)
 loose=[f(x*x*y) for x,y in zip(limitA,limitB)]
 u=[]
 for a,b in v:
  if u and a==u[-1][0]:u.pop()
  while len(u)>1:
   x,y=u[-2];z,w=u[-1]
   if (w-y)*(a-z)>(b-w)*(z-x):break
   u.pop()
  u.append((a,b))
 upper=max(a*a*b for a,b in u)
 for (a,b),(x,y) in zip(u,u[1:]):
  m=(y-b)/(x-a)
  if m<0:
   t=-2*(b-a*m)/(3*m)
   if a<t<x:upper=max(upper,t*t*(b+m*(t-a)))
 return dict(loose=loose,sharp=[f(lower),f(upper)],vertices=len(u),atom_range=[f(lower),f(max(a*a*b for a,b in v))])
def robust(lohi,d,eta):
 margin=6*log2((1+eta)/(1-eta))
 return lohi[0]-margin>d-.5 and lohi[1]+margin<d+.5
quad=[(cosh(i*.05),(1 if i in (0,200) else 2*(1+i%2))) for i in range(201)]
def logG(d,x):
 if d==3:return -x-log(x)
 if d==2:return log(sum(w*exp(-u*x) for u,w in quad))
 return log(sum(w*u*exp(-u*x) for u,w in quad))-log(x)
def fit(y):
 if min(y)<=0:return None
 ratios=log(y[0]/y[2]),log(y[0]/y[1])
 out=[]
 for d in (2,3,4):
  lo=.005;hi=50
  if logG(d,lo)-logG(d,4*lo)>ratios[0]:continue
  for _ in range(38):
   a=.5*(lo+hi)
   if logG(d,a)-logG(d,4*a)<ratios[0]:lo=a
   else:hi=a
  z=logG(d,a)-logG(d,2*a)-ratios[1]
  out.append((abs(z),d,a))
 return min(out) if out else None
def pp(y):
 r=fit(y)
 return dict(y=y,primary=raw(y),fit=r)
def direct(H):
 r={int(k):list(map(float,y)) for k,*y in (l.split() for l in Path('direct.txt').read_text().splitlines())}
 dt=.19671567867310397
 out=[]
 for i,name in enumerate(['t2','t3','t4','signed']):
  y=[fsum(exp(-.08*(t//4-1))*r[t][i+4*j] for t in sorted(r) if t%4==0) for j in range(3)]
  p=H[name][0,0] if i<3 else [a-b for a,b in zip(H['t2'][0,0],H['t2'][1,0])]
  front=[]
  for j,t in enumerate([25,49,97]):
   e=dt**(2*t)
   assert all(r[l][i+4*j]==0 for l in range(1,t))
   row=dict(t=t,expected=e,measured=r[t][i+4*j],error=r[t][i+4*j]/e-1)
   assert abs(row['error'])<1e-12
   front.append(row)
  out.append(dict(name=name,direct=pp(y),analytic=pp(p),relative=[a/b-1 for a,b in zip(y,p)],front=front))
 return out
def summary(v):
 return dict(min=min(v),median=median(v),max=max(v))
