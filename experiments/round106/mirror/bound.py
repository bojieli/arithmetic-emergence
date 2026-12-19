from fractions import Fraction as F
def radii(L,n=12):
 period=5*L
 def coeffs(a,b):
  for k in range(a,b):
   for i,j in [(k+1,k),(k,k+1),(k+1,-k),(-k,k+1)]:
    if (i+2*j)%5==0 and (4*i+3*j)//5%L in (1,L-1):yield k
 starts=list(coeffs(2,period+2))
 assert starts==[k-period for k in coeffs(period+2,period*2+2)]
 def series(k):
  m=k+period*n
  return sum(F(2,i*(i+1)) for i in range(k,m,period))+F(2,m*m)+F(2,m*period)
 r=sum(map(series,starts))
 assert r<F(241,1000)
 if L%12==0:assert r<F(47,1000)
 H=F(1,2000)*F(1,25)**5
 # Absolute pre-averaging measurement noise for 50 x 19 visible sites.
 noise=F(2,10**15) if L%12 else F(7,10**15)
 rel=F(53,1000) if L%12 else F(184,1000)
 assert 2*(950*noise+F(1,10**45))**2<(H*rel)**2
 assert H*rel<F(1,10**11)<H*(1-r-rel)
 def span(x):return 2*(x+x**3/(6*(1-x*x)))
 assert span(r+rel)<F(628,1000)
 return dict(L=L,orders=starts,alias=float(r),angle=float(span(r)),raw=float(noise),noisy_angle=float(span(r+rel)))
if __name__=='__main__':
 for L in (6,12,30,60,84,132,216):print(radii(L))
