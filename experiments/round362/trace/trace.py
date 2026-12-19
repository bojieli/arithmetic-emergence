import numpy as np
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
rng=np.random.default_rng(362)
def test(r):
 z=np.exp(2j*np.pi*r/5)
 X=np.roll(np.eye(5),1,axis=0);Y=np.diag(z**np.arange(5))
 def U(u,v,w,t):
  return z**int(t)*np.linalg.matrix_power(X,int(u))@np.linalg.matrix_power(Y,int(v))
 def graph(edges):
  x=np.array([e[0]for e in edges],float)
  J=np.array([e[4]for e in edges],float)
  A=np.array([U(*e[:4])for e in edges])
  def spectrum(p):
   B=np.einsum('k,kij->ij',J*np.exp(1j*p*x),A)
   return np.linalg.eigvalsh(2*np.eye(5)*J.sum()-B-B.conj().T)
  return spectrum
 def k(f,h):
  return (f(h)+f(-h)-2*f(0))/(2*h*h)
 errs=[];deficits=[]
 for s in range(100):
  edges=[(1,0,0,0,1.),(0,1,0,0,1.),(5,0,0,0,1/25)]
  for _ in range(14):
   edges.append((*rng.integers(-7,8,3),int(rng.integers(5)),rng.uniform(.01,.4)))
  f=graph(edges)
  T=sum(j*u*u for u,v,w,t,j in edges)
  b=sum(j*u*u*(np.cos(2*np.pi*t*r/5)if u%5==v%5==0 else 0.)for u,v,w,t,j in edges)
  vals=[k(f,h).mean()for h in [.001,.0005]]
  errs.append([abs(x-b)/T for x in [*vals,(4*vals[1]-vals[0])/3]])
  deficits.append((T-b)/T)
 print('trace r, max errors, deficit min/max',r,np.max(errs,axis=0),min(deficits),max(deficits))
 assert np.max(errs,axis=0)[2]<1e-7 and min(deficits)>0
 for name,terms in [('near',{1:1}),('central',{1:1,5:1/25}),('two',{1:.8,-4:.2,5:1/25}),('three',{-4:.12,1:.96,6:-.08,5:1/25})]:
  f=graph([(s,0,0,0,j)for s,j in terms.items()]+[(0,s,0,0,j)for s,j in terms.items()])
  T=sum(j*s*s for s,j in terms.items())
  C=(4*k(f,.001)-k(f,.002))/3
  print('curvature',r,name,T,C,'relative',C/T)
  if name=='three':
   assert np.max(np.abs(C-1))<1e-7
   for p in [.2,.1,.05,.025]:
    print('max fractional curvature departure',r,p,max(abs((f(p)-f(0))/p**2-1)))
for r in [1,2]:test(r)
# Single-axis link symbol D. Verify the Laurent factorization exactly.
def mul(a,b):
 c=defaultdict(F)
 for i,x in a.items():
  for j,y in b.items():c[i+j]+=x*y
 return {i:x for i,x in c.items() if x}
D={-4:F(3,25),1:F(24,25),6:F(-2,25)}
assert sum(D.values())==1 and all(sum(v*s**k for s,v in D.items())==0 for k in [1,2])
DD=mul(D,{-i:v for i,v in D.items()})
W=mul({0:2,5:-1,-5:-1},{0:2,5:-1,-5:-1})
assert all(DD.get(i,0)+F(6,625)*W.get(i,0)==int(i==0) for i in range(-15,16))
print('positive energy Laurent identity OK')
def first(terms,f):
 data={(0,0,0):1,(0,0,1):-1}
 for t in range(1,6):
  out=defaultdict(int)
  for (x,y,z),n in data.items():
   for l,j in terms.items():
    for s in (l,-l):
     out[x+s,y,z]+=j*n
     out[x,y+s,(z+s*f[x%5])%5]+=j*n
  data=out
  for x,y in [(4,1),(24,6)]:
   if (x,y,0) in data or any((x,y,z)in data for z in range(5)):
    if t==(5 if x==24 or len(terms)==1 else 2):
     c=[data.get((x,y,z),0) for z in range(5)]
     print('route',list(terms),f,x,y,t,c,'scale',25**t)
     assert (not any(c))==(f==list(range(5)) and t==5)
for terms,f in product([{1:25},{-4:3,1:24,6:-2,5:1}],[list(range(5)),[0,1,0,0,1]]):first(terms,f)
