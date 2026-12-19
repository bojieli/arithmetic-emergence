"""Integer consistency checks for the uniform bound. The proof for arbitrary p is in report.md."""
from fractions import Fraction as F
def audit(p):
 m=3*p-1
 B=5*p-2
 L=12*B
 cols=(m,m+2*p*B,m-2*p*B)
 bins=(1,1+4*B,1-4*B)
 assert len({s*j%L for s in (-1,1) for j in bins})==6
 assert all((2*c-B)//p==j and c%2==0 and j%2==1 and j%B==1 for c,j in zip(cols,bins))
 for r in range(1,8*B):
  for v in (r-1,1-r,r+1,-r-1):
   if (r+2*v)%p:continue
   for c in cols:
    assert (c*r+B*v)%p==0
    freq=(c*r+B*v)//p
    if not any((freq-j)%L==0 or (freq+j)%L==0 for j in bins):continue
    assert r%2==0 and v%2==1 and (r-2)%(2*B)*( (r+2)%(2*B) )==0
    if r<2*B-2:assert (r,v)==(2,-1)
 E=F(1,4*25**p)
 u=F(96,(2*B-3)**2)
 clip=F(27,10**50)/E
 assert u<F(1,p)
 if p<=33:assert u+clip<F(1,p)
 H=E/500
 eta=(F(1,p)-u-clip)*H/(6*50*p*p)
 return dict(p=p,B=B,L=L,ideal_bound=float(u),clipped_bound=float(u+clip),H=float(H),
     raw_error_upper=float(eta) if eta>0 else None)
