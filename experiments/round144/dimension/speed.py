from fractions import Fraction as F
from math import comb, sqrt, log
import json
def add(*terms):
 a=[F(0)]*max(map(len,terms))
 for t in terms:
  for i,x in enumerate(t):a[i]+=x
 return a
def prod(*terms):
 a=[F(1)]
 for t in terms:
  b=[F(0)]*(len(a)+len(t)-1)
  for i,x in enumerate(t):
   for j,y in enumerate(a):b[i+j]+=x*y
  a=b
 return a
def bern(p):
 n=len(p)-1
 return [sum(p[i]*F(comb(k,i),comb(n,i)) for i in range(k+1)) for k in range(n+1)]
r=F.from_float(1+.04*(.2*log(84.79318771573914)-.8))
k0=F('.20890894205034952')
k=k0/64
w=1+k0-k
L=12*(1+k0)/25
A=[1+r,-L]
B=[1+1/r,-L]
S=add(A,B)
T=add([1],prod([F(1,2)],A,A,B,B),prod([F(-1,2)],S,S))
D=[(i+1)*x/L for i,x in enumerate(T[1:])]
G=add([1],prod([-1],T,T))[1:]
u=(1+1/r)**2*(1+r*r)/8
V2=(25*w+k)*u/25
R=add(prod([V2],G),prod([-L/F(100)], [25*w+k], [1,-1], D,D))
print(json.dumps({'r':float(r),'v_bound':sqrt(V2),'v_bound_t30':30*sqrt(V2),'1-T² over scaled x':list(map(float,bern(G))),'gap':list(map(float,bern(R)))},indent=2))
assert min(bern(G))>0 and min(bern(R))>=0
