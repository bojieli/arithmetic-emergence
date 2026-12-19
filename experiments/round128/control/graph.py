from math import fsum,sqrt,sin,cos,tau,hypot
from itertools import product
from pathlib import Path
import sys
sys.dont_write_bytecode=True
sys.path.insert(0,'../../round117/limit')
from run import K,M
from random import Random
rng=Random(128)
sites=list(product(range(10),range(10),range(10),range(5)))
size=len(sites)
def idx(x,y,w,z):return ((10*(x%10)+(y%10))*10+w%10)*5+z%5
def hops(i,n):
 x,y,w,z=sites[i]
 return [idx(x+n,y,w,z),idx(x,y+n,w,z+n*x),idx(x,y,w+n,z)]
edges={}
for step in (1,4,5):
 links=[]
 for i in range(size):
  js=hops(i,step)
  for axis,j in enumerate(js):
   t=i
   for _ in range(step):t=hops(t,1)[axis]
   assert t==j
   links.append((i,j))
 edges[step]=links
def L(v,weights):
 z=[0.]*size
 for n,k in weights.items():
  for i,j in edges[n]:
   a=k*(v[i]-v[j])
   z[i]+=a;z[j]-=a
 return z
def linear(x,y,k):return [i+k*j for i,j in zip(x,y)]
C=12*(1+K)
def P(v):
 z=[]
 for i in range(0,size,5):z.extend([sum(v[i:i+5])*.2]*5)
 return z
def S(v):return linear(P(v),L(P(v),free),-1/C)
def B(v):return linear(linear(v,P(v),-1),S(v),1)
def bond(u,w):
 s=S(u);v=B(u);b=[x/hypot(x,e) for x in s]
 m=[0.]*size;y=[0.]*size
 for n,k in w.items():
  for i,j in edges[n]:
   a=v[i]-v[j]
   m[i]+=.5*k*a*a;m[j]+=.5*k*a*a
   g=k*(b[i]+b[j])*a;y[i]+=g;y[j]-=g
 d=[e**2*t/hypot(x,e)**3 for x,t in zip(s,m)]
 return dot(b,m),linear(S(d),B(y),1),abs(fsum(m)-dot(v,L(v,w)))
def dot(x,y):return fsum(i*j for i,j in zip(x,y))
def peak(x):return max(map(abs,x))
x=[rng.uniform(-1,1) for _ in sites];u=[rng.uniform(-1,1) for _ in sites]
checker=[(-1.)**(x+y+w) for x,y,w,z in sites]
def comm(a,b):return peak(linear(L(L(x,{a:1}),{b:1}),L(L(x,{b:1}),{a:1}),-1))
with open('graph.txt','w') as out:
 print('commutators L1/L5 L4/L5 L1/L4',comm(1,5),comm(4,5),comm(1,4),file=out)
 print('epsilon checker source_free gradient_diff normalized_form_error gap_error',file=out)
 for e in [1,.25,.0625]:
  free={1:K*e*e,5:1+K-K*e*e};weights={1:.8*K*e*e,4:.2*K*e*e}
  y=[e*t for t in u];t=e*1e-5
  V,grad,form=bond(y,weights)
  dif=abs((bond(linear(y,x,t),weights)[0]-bond(linear(y,x,-t),weights)[0])/(2*t)-dot(x,grad))
  err=0
  for j,m in enumerate(M):
   a=1-m/(2*K);b=(4-2*cos(tau*(j+1)/5)-m/K)*a-1
   for k in range(-2,3):
    w=[[1,a,b,b,a][i%5]*cos(tau*((j+1)*z+k*n)/5) for i,y0,n,z in sites]
    target=m+4*K*sin(k*tau/10)**2
    for op in (weights,free):
     err=max(err,peak(linear(L(w,op),w,-e*e*target))/e**2)
  print(e,peak(S(checker)),peak(bond(checker,weights)[1]),dif/max(abs(dot(grad,x)),1e-30),form/max(abs(V),1e-30),err,file=out)
