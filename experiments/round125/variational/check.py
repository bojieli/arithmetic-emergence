from fractions import Fraction as F
# E(x,y)=exp(-2x)[T-V exp(y)+G exp(mx+2y)+P exp(-nx+(p+1)y)].
# Use P=1. Test derivatives via monomial exponents before simplifying.
def derivatives(d,p,G):
 m=d-4;n=2*p-d
 T=((d-2)*G+d)/F(2);V=2*G+p+1
 terms=[(T,-2,0),(-V,-2,1),(G,m-2,2),(F(1),-n-2,p+1)]
 def D(i,j):return sum(w*x**i*y**j for w,x,y in terms)
 assert D(1,0)==D(0,1)==0
 assert D(0,0)==(m*G-n)/F(2)
 xx,xy,yy=D(2,0),D(1,1),D(0,2)
 assert xx==m*(m-2)*G+n*(n+2) and xy==2*m*G-(p+1)*n and yy==2*G+p*(p+1)
 return xx*yy-xy**2
print('d p r delta+alpha high_power det_0 det_at_threshold_or_slope tail_exponent')
for p in (3,5):
 for d in range(4,2*p):
  m=d-4;n=2*p-d;s=F(2*d,d-2)
  r=max(s,F(d,2))
  th=F(1) if r==s else (1/r-F(1,p+1))/(1/s-F(1,p+1))
  delta=d/(2*r)
  alpha=th/2+(1-th)/(p+1)
  high=F(d,2*p)
  assert 0<=th<=1 and 0<delta<=1 and high<1
  assert delta+alpha>=1 and (delta+alpha==1)==(d==4)
  assert 2+F(2,p)<2+F(4,d)<=s
  assert d-p*(d-2)<0
  u,v,w=(derivatives(d,p,F(t)) for t in (0,1,2))
  assert (w+u-2*v)/2==-2*m*(m+2)
  assert u==(p+1)*n*d>0
  edge=derivatives(d,p,F(n,m)) if m else v-u
  assert edge>0
  print(d,p,r,delta+alpha,high,u,edge,d-p*(d-2))
 # At and above the critical dimension, optimized density scaling.
 for d in (2*p,2*p+1,100):
  a=F(d,p)
  assert a>=2 and 2+2*a-d<a
  assert (a==2)==(d==2*p)
