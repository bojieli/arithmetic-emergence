"""Forward data generator for one projected impulse. All spatial counts use integers."""
from collections import defaultdict
from functools import lru_cache
from fractions import Fraction as F
from decimal import Decimal as D,getcontext
from math import comb,gcd
getcontext().prec=315
@lru_cache(None)
def transverse(s,n,q,L):
 # Walk on the actual coherent torus with unmodified twist. Return to one selected state.
 now={(0,0,0):1}
 observations=[]
 for k in range(L+1):
  observations.append(now.get((0,0,0),0))
  if k==L:break
  nxt=defaultdict(int)
  for (x,y,z),u in now.items():
   nxt[(x+1)%s,y,z]+=u
   nxt[(x-1)%s,y,z]+=u
   nxt[x,(y+1)%s,(z+q*x)%n]+=u
   nxt[x,(y-1)%s,(z-q*x)%n]+=u
  now=nxt
 return tuple(observations)
def measured(m,s,q,L):
 n=gcd(m,q*s)
 b=gcd(m,q*s*s)//n
 # Any nonempty transverse segment averages the silent counter copies exactly once.
 t=transverse(s,n,q%n,L)
 line=[1]+[0]*(s-1)
 axial=[]
 for i in range(L+1):
  axial.append(line[0])
  line=[line[j-1]+line[(j+1)%s] for j in range(s)]
 return [F(axial[i])+F(sum(comb(i,j)*t[j]*axial[i-j] for j in range(1,i+1)),b) for i in range(L+1)]
def calibration(j):
 eta=D('1.003521721648241')
 a,b=1+eta,1+1/eta
 beta=D('.04')*D('.20890894205034952')/(4**j)
 return tuple(x-6*beta for x in (a,b,b,a)),beta
def wave(moments,j):
 # Evaluate successive polynomials in the adjacency at the impulse.
 alpha,beta=calibration(j)
 n=len(moments)
 P=[D(1)]
 Q=[]
 out=[]
 M=[D(v.numerator)/v.denominator for v in moments]
 for t in range(n):
  out.append(sum(u*v for u,v in zip(P,M)))
  R=[D(0)]*(len(P)+1)
  for k,z in enumerate(P):
   R[k]+=alpha[t%4]*z
   R[k+1]+=beta*z
  for k,z in enumerate(Q):R[k]-=z
  Q,P=P,R
 return out
