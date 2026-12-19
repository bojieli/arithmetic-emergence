from math import *
from itertools import product
from collections import Counter
from functools import lru_cache
from pathlib import Path
import random
K0=.20890894205034987;h=.2
rng=random.Random(130)
I=range(4);pairs=[(i,j)for i in I for j in I if j>=i]
def diag(x):return [[x[i] if i==j else 0 for j in I]for i in I]
def mat(f):return [[f(i,j) for j in I]for i in I]
def pack(H):return [H[i][j] for i,j in pairs]
def unit(a,b):return mat(lambda i,j:float((i,j)==(a,b) or (i,j)==(b,a)))
basis=[unit(*a)for a in pairs]
def rank(rows):
 rows=[list(x)for x in rows];r=0
 for j in range(len(rows[0])):
  if r==len(rows):break
  k=max(range(r,len(rows)),key=lambda i:abs(rows[i][j]))
  if abs(rows[k][j])<1e-9:continue
  rows[r],rows[k]=rows[k],rows[r]
  a=rows[r][j];rows[r]=[x/a for x in rows[r]]
  for i in range(r+1,len(rows)):rows[i]=[x-rows[i][j]*y for x,y in zip(rows[i],rows[r])]
  r+=1
 return r
def action(H,p,G):
 t=[p[i]*G[i] for i in I]
 s=sum(p[i]*t[i]for i in I)
 u=sum(G[i]*H[i][i] for i in I)
 v=[G[i]*sum(t[j]*H[i][j]for j in I) for i in I]
 div=sum(p[i]*v[i]for i in I)
 E=mat(lambda i,j:s*G[i]*G[j]*H[i][j]-t[i]*v[j]-t[j]*v[i]+t[i]*t[j]*u-(i==j)*G[i]*(s*u-div))
 C=[v[i]-.5*t[i]*u for i in I]
 return E,C
def div(E,p):return [sum(E[i][j]*p[i]for i in I)for j in I]
def gauge(p,r):return mat(lambda i,j:p[i]*(j==r)+p[j]*(i==r))
def bound(v):return max(map(abs,v))
def inspect(p,G):
 gaugevec=[gauge(p,r)for r in I]
 ge=max(bound(pack(action(H,p,G)[0]))for H in gaugevec)
 pairsEC=[action(H,p,G) for H in basis]
 ward=max(bound(div(E,p)) for E,C in pairsEC)
 E=[pack(e) for e,_ in pairsEC];CC=[c for _,c in pairsEC]
 rg=rank(list(map(pack,gaugevec)));re=rank(E);rc=rank(CC)
 if all(G) and any(p):assert re==rc==rg==4
 return (sum(g==0 for g in G),int(any(p)),int(any(x*g for x,g in zip(p,G))),re,rc,rg,10-re-rg),ge,ward
def symbol(N,k,e):
 K=K0*e*e;H=1+K0-K
 d=[2*sin(pi*i/N) for i in k]
 B=[0 if i and (i*5)%N==0 else 1+2*cos(tau*i/N)+2*cos(2*tau*i/N) for i in k]
 F=[K+H*b*b for b in B]
 f=[a*b*sqrt(H) for a,b in zip(d,B)]
 lam=sum(g*x*x for g,x in zip(F,d))
 ref=sum(4*K*sin(pi*i/N)**2+4*H*sin(5*pi*i/N)**2 for i in k)
 return d,F,f,lam,abs(ref-lam)
@lru_cache(None)
def counts(N,k,e):
 d,F,f,lam,err=symbol(N,k,e)
 # Congruence to canonical signs before rank. Inactive entries keep their covariant p.
 z=sqrt(lam) or 1
 p=[-sqrt(lam)/z]+[a*sqrt(b)/z if b else a for a,b in zip(d,F)]
 G=[-1]+[float(b>0) for b in F]
 stats,ge,ward=inspect(p,G)
 direct=None
 if e==0:
  direct,ge2,ward2=inspect([-sqrt(lam)/z]+[x/z for x in f],[-1,1,1,1])
  ge=max(ge,ge2);ward=max(ward,ward2)
 # Raw anisotropic, non-normalized test off shell
 p2=[-.81]+d;G2=[-1]+F
 hs=mat(lambda i,j:cos(i+j+.3))
 off=bound(div(action(hs,p2,G2)[0],p2))
 bad=bound(div(action(hs,p2,G2)[0],[p2[0]]+[sin(tau*i/N) for i in k]))
 return stats,direct,ge,ward,err,off,bad
def run():
 with open('ranks.txt','w')as out:
  print('N epsilon operator singular_directions p_nonzero raised_p_nonzero rank_E rank_C rank_gauge raw_kernel_quotient count',file=out)
  for N in [10,20]:
   for e in [1,1/32,0]:
    co=Counter();mx=[0]*5
    for k in product(range(N),repeat=3):
     stats,direct,*checks=counts(N,tuple(sorted(min(i,N-i) for i in k)),e)
     co[('metric',*stats)]+=1
     if direct:co[('direct5',*direct)]+=1
     mx=list(map(max,mx,checks))
    for row,n in sorted(co.items()):print(N,e,*row,n,file=out)
    print('# errors gauge Ward factorization offshell_Ward mismatched_divergence',*mx,file=out)
    assert max(mx[:4])<1e-9 and mx[4]>1
if __name__=='__main__':run()
