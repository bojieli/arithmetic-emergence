"""Decoders from local observations only. No knowledge of the hidden m, q or s."""
from decimal import Decimal as D,getcontext
from fractions import Fraction as F
from math import gcd,comb
from functools import lru_cache
from collections import defaultdict
getcontext().prec=315
@lru_cache(None)
def paths(L):
 # Unwrapped four-direction walks. A positive Y move accumulates the current X.
 now={(0,0,0):1}
 summaries=[]
 for k in range(L+1):
  groups=defaultdict(int)
  for (x,y,area),w in now.items():
   groups[gcd(x,y),abs(area)]+=w
  summaries.append(groups)
  if k==L:break
  nxt=defaultdict(int)
  for (x,y,z),w in now.items():
   nxt[x+1,y,z]+=w
   nxt[x-1,y,z]+=w
   nxt[x,y+1,z+x]+=w
   nxt[x,y-1,z-x]+=w
  now=nxt
 return summaries
@lru_cache(None)
def expected(s,d,L):
 # Predicted unaveraged counts. Reduce the endpoint and area only after each walk.
 transverse=[sum(w for (inc,z),w in row.items() if inc%s==0 and z%d==0) for row in paths(L)]
 axial=[sum(comb(i,j) for j in range(i+1) if (2*j-i)%s==0) for i in range(L+1)]
 out=[]
 for i in range(L+1):
  extra=sum(comb(i,j)*axial[i-j]*transverse[j] for j in range(1,i+1))
  out.append((axial[i],extra))
 return tuple(out)
def candidates(s,b):
 return [d for d in range(1,s+1) if s%d==0 and d%b==0 and gcd(s,d*b)==d]
def exact(moments):
 s=next((i for i in range(1,len(moments),2) if moments[i]),None)
 if s is None:return None
 b=F(4)/(moments[2]-2)
 assert b.denominator==1
 b=int(b)
 choices=candidates(s,b)
 length=s
 winner=None
 remain=[]
 for d in choices:
  template=expected(s,d,len(moments)-1)
  diff=next((i for i,(a,v) in enumerate(template) if F(a*b+v,b)!=moments[i]),None)
  if diff is None:remain.append(d)
  else:length=max(length,diff)
 return dict(s=s,b=b,choices=choices,remaining=remain,first_unique=length if len(remain)==1 else None)
def recover_wave(samples,cal,bits):
 # Return m_k(n)=<0|B^k P_n|0>. P_-1=0 gives a fixed left boundary.
 alpha,beta=cal
 y=list(samples)
 L=len(y)-1
 bound=(2+max(map(abs,alpha)))/beta
 errors=[D(2)**(-bits)]
 moments=[samples[0]]
 s=None
 b=None
 choices=[]
 for k in range(1,L+1):
  y=[(y[i+1]-alpha[i%4]*y[i]+(y[i-1] if i else 0))/beta for i in range(len(y)-1)]
  moments.append(y[0])
  errors.append(bound*errors[-1])
  if k%2==1 and s==None:
   if errors[-1]>=1:return None
   if y[0]>1:s=k
  if s is None:continue
  if b is None:
   if s<3:return None
   bins=[v for v in range(1,s+1) if abs(moments[2]-2-D(4)/v)<=errors[2]]
   if len(bins)!=1:return None
   b=bins[0]
   choices=candidates(s,b)
  def compatible(d):
   return all(abs(moments[i]-D(a)-D(z)/b)<=errors[i] for i,(a,z) in enumerate(expected(s,d,L)[:k+1]))
  choices=[d for d in choices if compatible(d)]
  if not choices:raise ValueError('data inconsistent')
  if len(choices)==1:return dict(s=s,b=b,d=choices[0],ticks=k)
 return None
