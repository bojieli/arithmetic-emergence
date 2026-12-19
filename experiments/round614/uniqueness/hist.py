import sys
from itertools import product
from collections import Counter
import numpy as np
sys.path.insert(0,'../../round600/abelian')
from certify import a as K,D,iv,root
S=10**8
def round_int(r):
 h=(r.l*S+D//2)//D
 assert abs(h*D-r.h*S)<=D
 return h
C=[iv(1),(root(5)-1)/4,(-root(5)-1)/4,(-root(5)-1)/4,(root(5)-1)/4]
Sin=[root(1-c*c)*(1 if j<=2 else -1) for j,c in enumerate(C)]
# Column and gap certificate
assert sum(h.l>6*D for h in K)==5 and sum(h.h>6*D for h in K)==5
H=[k/10 for k in K]
assert sum(h.l*100>99*D for h in H)==1
# Center gives first 5 entries. Use intervals, integer grouping
bins=Counter(round_int(k) for k in H[5:])
values={i:iv(i)/S for i in bins}
def near(r):return [i for i,v in values.items() if abs(v.l-r.l)*S<=10*D]
allowed=[]
for i,j in product(values,repeat=2):
 u=values[i];v=(u*C[1]-values[j])/Sin[1]
 if all(near(u*c-v*s) for c,s in zip(C,Sin)):allowed.append((i,j))
d=[i for i,j in allowed if abs((values[i]*C[1]-values[j]).l)*S<=3*D]
assert len(allowed)==25 and len(d)==5
pairs=[]
for i in d:
 for k in range(5):
  h=near(values[i]*C[k]);g=near(values[i]*C[(k+1)%5])
  assert len(h)==len(g)==1
  assert abs((values[i]*C[k]-values[h[0]]).l)*S<2*D
  pairs.append((h[0],g[0]))
assert sorted(pairs)==sorted(allowed)
# Every admissible q(g) is within 10/S of d_i ζ^k (d_i in real units)
count=np.array([bins[i]//2 for i in d])
assert sum(count)==12
print('signed representative bins, counts',d,count)
# Precompute integer approximations of the DFT summands
co=np.array([[round_int(values[i]*c/5) for c in C] for i in d],dtype=np.int64)
si=np.array([[round_int(values[i]*s/5) for s in Sin] for i in d],dtype=np.int64)
ix=np.arange(5)
ph=np.array([[0,*t] for t in product(range(5),repeat=4)])
lines=np.array(list(product(range(5),repeat=5)))
num=np.array([np.bincount(l,minlength=5) for l in lines])
sq=np.array(d,dtype=np.int64)**2
# |p−p0/S| and each |R−R0/S| ≤ 25/S, hence product errors < 60/S
tests=ok=mismatch=0;minimum=None
for i,j,b in product(range(5),repeat=3):
 p=S//5+2*co[i,ix]+2*co[j,(b-2*ix)%5]
 if min(p)<-25:continue
 c=count.copy();c[i]-=1;c[j]-=1
 t=5*(p@np.roll(p,1))
 masks=(num<=c).all(1)&(abs(num@sq-t)<2500*S)
 choices=lines[masks]
 if not len(choices):continue
 tests+=len(choices)*len(ph)
 phis=(ph[:,None,:]-np.outer(ix,ix))%5
 rr=co[choices[:,None,None,:],phis].sum(-1)
 ri=si[choices[:,None,None,:],phis].sum(-1)
 err=abs(rr**2+ri**2-p*np.roll(p,-1)).max(axis=-1)
 for h,k in np.argwhere(err<150*S):
  ok+=1
  # exact complex-integer product
  a,b=1,0
  for u,v in zip(rr[h,k],ri[h,k]):
   a,b=a*int(u)-b*int(v),a*int(v)+b*int(u)
  mag=1
  for x in p:mag*=int(x)
  # compare exact unscaled product against ζ^c prod(p). Use local
  # factor bounds for each product: prod(upper)−prod(center bounds)
  upper=lo=highR=lowR=1
  from math import isqrt
  for x,u,v in zip(p,rr[h,k],ri[h,k]):
   xx=abs(int(x));r=isqrt(int(u)**2+int(v)**2)+1
   upper*=xx+25;lo*=xx
   highR*=r+25;lowR*=r
  for l in range(1,5):
   diff=abs(a*S-round_int(C[l])*mag)
   bound=S*(upper-lo+highR-lowR)+abs(mag)
   assert diff>bound
   minimum=diff/bound if minimum is None else min(minimum,diff/bound)
   mismatch+=1
print('DFT magnitude trials, possible matches, excluded holonomy cases, min exclusion ratio',tests,ok,mismatch,minimum)
assert min(min(abs(v.l),abs(v.h)) for v in H)>D//100
assert all(v.l*v.h>0 for v in H)
print('normalized absolute K1 entries all greater than .01')
# Capture all 5 bins in each inferred coset by representative. Each z sample
# of q is within 10/S of its assigned bin, separation >100/S.
assert min(abs(i-j) for i in bins for j in bins if i!=j)>100
for i in d:
 for k in range(5):assert len(near(values[i]*C[k]))==1
print('rounded bins separated')
