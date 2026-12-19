"""Proof by rational bounds of the matched-pair nonlinear contrast."""
from fractions import Fraction as F
from collections import Counter,defaultdict
from math import isqrt,log
from pair import models,V
def verify(m):
 A=m[1]
 counts=Counter()
 for i in range(28):
  for j in range(28):
   if A[i][j]:
    C=[x for x in range(28) if A[i][x] and A[j][x]]
    counts[sum(A[x][y] for x in C for y in C)//2]+=1
 return counts
def edge(i,j,m):
 A=m[1]
 assert A[i][j]
 B=[[0]*4 for _ in range(4)]
 for t in range(28):
  for u in range(28):
   if t in (i,j) or u in(i,j):continue
   B[2*A[i][t]+A[j][t]][2*A[i][u]+A[j][u]]+=A[t][u]
 return B
for m in models:print(verify(m))
a,b=[edge(26,21,m) for m in models]
s=[1,-1,-1,1]
assert all(b[t][u]-a[t][u]==-2*s[t]*s[u] for t in range(4) for u in range(4))
K=F('0.20890894205034952')
k=K/64
J=1+K-k
C=12*(1+K)
g=1+.04*(.2*log(84.79318771573914)-.8)
def bound(h):
 d=defaultdict(F)
 def add(p,x,y):
  # Q(x,y) times p, expressed as a linear combination of reciprocal square roots.
  d[x]+=p*(x*(x-y)+(x-y)**2/(2*(1+x*x)))
  d[y]+=p*y*(x-y)
 for t in range(4):
  for u in range(4):
   x=h*k*(t//2+t%2)/(12*C)
   y=h*J*(176*(u//2+u%2)+17600)/(12**5*C)
   add(s[t]*s[u]*k*(t//2)/12,x,y)
   add(s[t]*s[u]*J*(176*(u//2)+8800)/12**5,y,x)
 # Full difference times the positive checker factor g, for Δe=−1.
 factor=-4*F('.02')*F('.032')*k*F('.2')*40/(C*12**4)
 scale=10**65
 low=high=F(0)
 for z,v in d.items():
  p=factor*v
  y=F(scale**2,1)/(1+z*z)
  a=isqrt(y.numerator//y.denominator)
  low+=p*F(a+(p<0),scale)
  high+=p*F(a+(p>0),scale)
 assert high>=low>0
 return low,high
for row in open('pair.txt'):
 i,j,h,a,b,c,d=row.split()
 if i!='26' or j!='21':continue
 l,u=bound(F(h))
 print(h,float(l),float(u),'width',float(u-l),'predicted',float(l)/g,'observed',float(d))
 assert abs(float(d)/(float(l)/g)-1)<1e-12
