import sys
from itertools import product
from collections import Counter
from math import isqrt
import numpy as np
sys.path.insert(0,'../../round600/abelian')
from certify import a as K,D,iv,root
S=10**8
def rnd(r):
 h=(r.l*S+D//2)//D
 assert abs(h*D-r.h*S)<=D
 return h
C=[iv(1),(root(5)-1)/4,(-root(5)-1)/4,(-root(5)-1)/4,(root(5)-1)/4]
Sin=[root(1-c*c)*(1 if j<=2 else -1) for j,c in enumerate(C)]
H=[rnd(k/10) for k in K]
bins=Counter(H);V={i:iv(i)/S for i in bins}
assert min(abs(i-j) for i in H for j in H if i!=j)>600000
assert sum(abs(i)<10*S//100 for i in H)<50
assert max(H[1:])<75*S//100
print('near-zero count per 125 at .10',sum(abs(i)<10*S//100 for i in H))
def near(r):return [i for i,v in V.items() if abs(v.l-r.l)*S<=525000*D]
allowed=[]
for i,j in product(V,repeat=2):
 u=V[i];v=(u*C[1]-V[j])/Sin[1]
 if all(near(u*c-v*s) for c,s in zip(C,Sin)):allowed.append((i,j))
d=[i for i,j in allowed if abs((V[i]*C[1]-V[j]).l)*S<=3*D]
assert len(allowed)==30 and len(d)==6
pairs=[]
for i in d:
 line=[]
 for k in range(5):
  h=near(V[i]*C[k])
  assert len(h)==1
  assert abs((V[i]*C[k]-V[h[0]]).l)*S<2*D
  line.append(h[0])
 assert sum(v in d for v in line)==1
 pairs.extend(zip(line,line[1:]+line[:1]))
assert sorted(pairs)==sorted(allowed)
d.remove(S)
count=np.array([bins[i]//2 for i in d]);assert sum(count)==12
print('signed representatives, counts',d,count)
co=np.array([[rnd(V[i]*c/5) for c in C] for i in d],dtype=np.int64)
si=np.array([[rnd(V[i]*s/5) for s in Sin] for i in d],dtype=np.int64)
ix=np.arange(5)
ph=np.array([[0,*t] for t in product(range(5),repeat=4)])
lines=np.array(list(product(range(5),repeat=5)))
num=np.array([np.bincount(v,minlength=5) for v in lines])
sq=np.array(d,dtype=np.int64)**2
tests=ok=0
phis=(ph[:,None,:]-np.outer(ix,ix))%5
T=212000
for i,j,b in product(range(5),repeat=3):
 p=S//5+2*co[i,ix]+2*co[j,(b-2*ix)%5]
 if min(p)<-T:continue
 c=count.copy();c[i]-=1;c[j]-=1
 t=5*(p@np.roll(p,1))
 masks=(num<=c).all(1)&(abs(num@sq-t)<24*T*S)
 choices=lines[masks]
 if not len(choices):continue
 tests+=len(choices)*len(ph)
 rr=co[choices[:,None,None,:],phis].sum(-1)
 ri=si[choices[:,None,None,:],phis].sum(-1)
 # bracket magnitude via integer sqrt once per p
 from math import prod
 hi=[isqrt(int(a)*int(b))+1+T for a,b in zip(p+T,np.roll(p+T,-1))]
 lo=[max(0,isqrt(int(a)*int(b))-T) for a,b in zip(np.maximum(p-T,0),np.roll(np.maximum(p-T,0),-1))]
 r2=rr**2+ri**2
 for h,k in np.argwhere(((r2>=np.array(lo)**2)&(r2<=np.array(hi)**2)).all(axis=-1)):
  ok+=1
  a,b=1,0
  for u,v in zip(rr[h,k],ri[h,k]):
   assert int(u)**2+int(v)**2>=(1200000)**2
   a,b=a*int(u)-b*int(v),a*int(v)+b*int(u)
  assert a>100*abs(b)
print('trial count, possible matches, all phases excluded',tests,ok)
