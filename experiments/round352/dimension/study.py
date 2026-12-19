from math import *
from functools import lru_cache
K=.20890894205034952
e=1+.04*(.2*log(84.79318771573914)-.8)
m=2+e+1/e
b=.0033339821809092386
a=4.406626198788042e-6
coeffs=[-231,2016,-9240,73920,13860,-2464,264]
def H(y):
 u=.04*y*(1+y*(-b+y*(a-y*.00004)))
 return u*(m-2-u)*(2*m-(m+2)*u+u*u)
def speed(d):return sqrt(2*m*(m-2)*(1+K)*3/d)
A=H(.125)
def conv(p,q,n):
 return [sum(p[j]*q[k-j] for j in range(k+1)) for k in range(n)]
def power(p,r,n):
 q=[p[0]**r]
 for j in range(1,n):q.append(sum(((r+1)*k-j)*p[k]*q[j-k] for k in range(1,j+1))/(j*p[0]))
 return q
def add(p,q,c=1):return [x+c*y for x,y in zip(p,q)]
@lru_cache(None)
def coeff(d,dip,n=12):
 # inverse series for per-axis Y density, d-fold convolution, then s=H(Y)
 t=[-2*(-1)**k*5**(2*k)/factorial(2*k) if k else 0 for k in range(n+1)]
 t2=conv(t,t,n+1)
 main=add(add(t,t2,1/12),conv(t,t2,n+1),1/90)
 P=[]
 for k in range(1,n+1):
  correction=-2*(-1)**k*sum(r*(1-5*j)**(2*k) for j,r in zip(range(-3,4),coeffs))/78125/factorial(2*k)
  P.append(3/d*((1+K)*main[k]+K*correction))
 base=[];pert=[]
 for k in range(n):
  v=power(P,-k-.5,k+1)
  base.append(v[k]*gamma(.5+k)/(2*pi))
  pert.append(sum(v[k-j]*(-1)**(j+1)/factorial(2*j) for j in range(1,k+1))*gamma(.5+k)/(2*pi))
 out=pert if dip==1 else (add([2*x for x in base],pert,-1) if dip==2 else base)
 for j in range(d-1):out=conv(out,base,n)
 out=[x/gamma(d/2+j) for j,x in enumerate(out)]
 h=[0,.04,-.04*b,.04*a,-.04*.00004]+[0.]*(n-4)
 h2=conv(h,h,n+1)
 yz=conv(add([m-2]+[0]*n,h,-1),add(add([2*m]+[0]*n,h,-m-2),h2),n+1)
 F=conv(h,yz,n+1)[1:]
 return [conv(out,power(F,-d/2-k,k+1),k+1)[k] for k in range(n)]
def val(p,x):
 y=0.
 for t in reversed(p):y=y*x+t
 return y
def lowmass(d,C):return sum(c*A**(i+d/2)/(i+d/2) for i,c in enumerate(C))
def profile(d,C,s):return s**(d/2-1)*val(C,s)
def greal(d,C,hi,s):
 if d%2:
  u=sqrt(s/A);q=(log1p(-u)-log1p(u))/sqrt(s);r=.5
 else:
  q=log(A/s-1);r=1.
 while r<d/2:q=A**r/r+s*q;r+=1
 y=val(hi,s/A)
 for x in C:
  y+=x*q
  q=A**r/r+s*q;r+=1
 return y
def angle(x):return 2*asin(sqrt(x)/2)
def response(d,dip,high,rho,detune=None,order=12):
 C=coeff(d,dip,order)
 mu,mu2,hi=high[1],high[2],high[5:]
 def G(s):
  re=greal(d,C,hi,s)
  im=pi*profile(d,C,s)
  if detune is not None:
   r=detune
   norm=mu2-2*r*mu+r*r
   return (mu+s-2*r+(s-r)**2*re)/norm,(s-r)**2*im/norm
  return re,im
 lo=0.;top=A*.7
 assert rho*top*G(top)[0]>1
 for _ in range(65):
  s=(lo+top)/2
  if rho*s*G(s)[0]<1:lo=s
  else:top=s
 x=(lo+top)/2
 re,im=G(x)
 eps=x*.00001
 gd=(G(x+eps)[0]-G(x-eps)[0])/(2*eps)
 L=x*im/(re+x*gd)
 wt=angle(x)
 rate=L/(2*sin(wt))
 return x,wt,im/wt,L,rate,G,re,gd
def survival(d,C,high,rho,mode,n=1024):
 x,wt,eta,L,rate,G,re,gd=mode
 W=min(80.,x*.45/L)
 # quadrature in detuning/L. Use stable differences for narrow lines.
 def values(u):
  v=L*u
  s=x+v
  y,z=G(s)
  den=-rho*(v*y+x*((y-re) if abs(v)>1e-6*x else v*gd))
  spectral=(1+rho)*z/pi/(den*den+(rho*s*z)**2)*L
  da=2*asin(v/(4*sin((angle(s)+wt)/2)))
  return spectral,da
 count=round(1/rate)
 mass=xx=yy=0
 for i in range(n):
  u=(i+.5)/n*W*2-W
  v,da=values(u)
  mass+=v
  xx+=v*cos(count*da);yy+=v*sin(count*da)
 return mass*(2*W/n),hypot(xx,yy)*(2*W/n)
def load():
 out={}
 for line in open('high.txt'):
  d,t,n,*v=map(float,line.split())
  out[int(d),int(t),int(n)]=v
 return out
fine=524288;coarse=131072
if __name__=='__main__':
 data=load()
 print('cutoff',A)
 for d in range(2,6):
  print('D c',d,speed(d))
  for t in (0,1):
   rates=[]
   for rho in [128,512,2048]:
    hi=data[d,t,fine];C=coeff(d,t)
    mode=response(d,t,hi,rho)
    x,th,eta,L,rate=mode[:5]
    mass,ret=survival(d,C,hi,rho,mode,4096)
    rates.append(rate)
    print('D type rho θ η widthCyclesInverse lifetime mass coherence',d,t,rho,*('%.10g'%z for z in [th,eta,rate,1/rate,mass,ret]))
   print('D type slope width vs mass',d,t,log(rates[-1]/rates[-2],4))
  hi=data[d,0,fine]
  s=.01;mu,mu2=hi[1:3]
  rho=(mu2-2*s*mu+s*s)/(s*(mu-s))
  # δ eigenstate in M inner product, projected weight of transformed probe v
  overlap=(1+rho)*(mu-s)**2/(mu2-2*s*mu+s*s)/(1+rho*(mu-s)**2/(mu2-2*s*mu+s*s))
  mode=response(d,0,hi,rho,.02)
  print('D trap rho pointWeight detunedS detunedWidth',d,rho,overlap,mode[0],mode[4])
