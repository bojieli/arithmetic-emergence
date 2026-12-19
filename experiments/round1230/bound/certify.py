"""Whole-line Dirac bounds. Arb LDL verification with positive weights."""
from flint import arb,ctx
from functools import lru_cache
ctx.prec=480
c=arb('.95').sqrt()
a=(arb(5).sqrt()-1)/4
b=(-arb(5).sqrt()-1)/4
def char(x):
 p,q,r=2-8*x,4-2*a-8*x,3-2*b-8*x
 return p*(q*r-1)-2*r
l,h=arb('.129'),arb('.130')
assert char(l)>0 and char(h)<0
for i in range(240):
 mid=(l+h)/2
 if char(mid)>0:l=mid
 else:
  assert char(mid)<0
  h=mid
mc=arb(l.mid(),(h-l).upper()).sqrt()
m1=((1-a)/4).sqrt()
print(mc.str(20),m1.str(20))
def certified(m,T,N,weights,bound):
 n=22
 a=arb(bound)
 x,w=zip(*(arb.legendre_p_root(n,j,True) for j in range(n)))
 @lru_cache(None)
 def block(l,i,j):
  t=arb(T)*l/(N-1)
  d=24*(x[i]-x[j])/c
  h=(t*t-d*d).sqrt()
  f=24*(w[i]*w[j]).sqrt()*m/(2*c)
  g=-(m*h).bessel_j(1)*f/h
  u=(m*h).bessel_j(0)*f
  return [(t+d)*g,-u,u,(t-d)*g]
 L=[];D=[]
 assert len(weights)==N
 for i in range(2*N*n):
  it,ii=divmod(i,2*n)
  ip,ik=divmod(ii,n)
  row=[];temp=[]
  for j in range(i+1):
   jt,jj=divmod(j,2*n)
   jp,jk=divmod(jj,n)
   if it==jt:
    y=(a*sum(weights)/weights[it]-1 if i==j else arb(0))
   else:y=-block(it-jt,ik,jk)[2*ip+jp]
   if j==i:
    z=y-sum(u*v for u,v in zip(row,temp))
    assert z>0,(i,z)
    D.append(z)
   else:
    z=y-sum(u*v for u,v in zip(L[j],temp))
    temp.append(z)
    row.append(z/D[j])
  L.append(row)
 # tensor Chebyshev tail estimate for both real and quadrature operators
 tmin=arb(T)/(N-1);eta=arb('1.3')
 r=48*eta.cosh()/c
 H=(tmin*tmin-r*r).sqrt()
 Im=r*r/(2*H)
 M=m/(2*c)*(tmin+r)/H*(m*Im).exp()
 error=2*48*2*8*M*(-n*eta).exp()/(1-(-eta).exp())**2
 print('T,N',T,N,'m',m.str(10),'LDL pivot min',min(D).str(8),'matrix cap',bound,'addition',error.str(8),'final upper',(a+error).str(10),flush=True)
 assert error<arb('.0001')
for m,lim in [(mc,['.8547','.6317','.4967']),(m1,['.8781','.6416','.5222'])]:
 for T,N,W,y in zip((256,2000,2000),(2,2,7),([1,1],[1,1],[22,12,11,10,11,12,22]),lim):
  certified(m,T,N,W,y)
# Positive-frequency Gaussian witness at both endpoints of [0,256].
def witness(m):
 n=108;W=18;K=arb('.25');R=24;T=128
 eta=arb('.4')
 d=K*eta.sinh();r=K*eta.cosh()
 h=m*m+(c*r)**2
 B=2*h*(W**2*d*d).exp()
 err=8*(-2*n*eta).exp()/(1-(-eta).exp())
 denError=(2*K)*B*err
 numError=(2*K)**2*B*R/arb.pi()*((2*R+2*c*T)*d).exp()*err
 u,w=zip(*(arb.legendre_p_root(n,j,True) for j in range(n)))
 x=[K*v for v in u]
 a=[K*w[j]*(-W**2*v*v/2).exp() for j,v in enumerate(x)]
 h=[(m*m+(c*v)**2).sqrt() for v in x]
 den=sum(2*a[j]*h[j]**2*(-W**2*v*v/2).exp() for j,v in enumerate(x))
 num=arb(0)
 for i in range(n):
  for j in range(i+1):
   y=x[i]-x[j]
   kernel=(2*(R*y).sin()/y if i!=j else R)
   num+=a[i]*a[j]*(h[i]*h[j]+m*m+c*c*x[i]*x[j])*kernel*((h[i]-h[j])*T).cos()/arb.pi()
 lower=(num-numError)/(den+denError)
 assert lower>arb('.8')
 print('Gaussian m',m.str(9),'numerr',numError.str(5),'denerr',denError.str(5),'lower',lower.str(12))
for m in (mc,m1):witness(m)
