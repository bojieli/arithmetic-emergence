from common import *
import sys,cmath,math
from array import array
from functools import lru_cache
sys.path.insert(0,'../../round117/species')
from eig import put,solve
@lru_cache(None)
def block(n,flux,x,y,vectors):
 a=array('d',[0.])*(2*n*n)
 for j in range(n):
  put(a,n,j,j,line(y+j*flux)+2*(k+J))
  for s,t in ((1,k),(5,J)):
   for h in (-s,s):put(a,n,j,(j+h)%n,-t*cmath.exp(1j*h*x))
 lam,V=solve(a,n,vectors)
 return [(v,abs(V[i][0])**2 if vectors else 1.) for i,v in enumerate(lam)]
def coords(A,t,shift):
 for j in range((t-shift)//2+1):
  yield pi*(2*j+shift)/A,(1 if 2*j+shift in (0,t) else 2)
def gen(A,r,W2,seam,p):
 for j in range(r//2+1):
  flux=2*pi*j/r
  m=1 if 2*j in (0,r) else 2
  if A==12:
   # Preserve the local spectral weight at x=0 even if r does not divide W.
   for y,cy in coords(W2,W2,p*seam):
    for lam,b in block(A,flux,pi*p/A,y,True):
     yield lam,b*cy*m/(W2*r)
  else:
   n=r//math.gcd(j,r)
   assert A%n==0 and W2%n==0
   for x,cx in coords(A,A//n,p):
    for y,cy in coords(W2,W2//n,p*seam):
     for lam,_ in block(n,flux,x,y,False):
      yield lam,cx*cy*n*m/(A*W2*r)
if __name__=="__main__":
 for A,rr,ww in [(12,R,W),(60,(1,3,12),(120,))]:
  for r in rr:
   for width,twist in [(A,0)]+list(product(ww,[0,1] if A==12 else [0])):
    for p in [0,1]:
     out=list(gen(A,r,width,twist,p))
     assert abs(sum(x[1] for x in out)-1)<1e-11
     print(A,r,width,twist,p,len(out))
     for v,t in out:print(v,t)
