from speed import *
from scipy.optimize import minimize
def bern(p,n):
 v=[sum((p[j]*comb(j,i)*(-1)**(j-i)*2**i for j in range(i,len(p))),F(0))for i in range(n+1)]
 return [sum(v[i]*comb(j,i)/comb(n,i)for i in range(j+1)) for j in range(n+1)]
def half(x):
 l=[];r=[]
 while x:
  l.append(x[0]);r.append(x[-1]);x=[(a+b)/2 for a,b in zip(x,x[1:])]
 return l,r[::-1]
def certificate(law):
 if law=='L3':hmin,hmax,cap,top=F('.23'),F('.54'),F('1.50'),F('1.5015282317')
 else:hmin,hmax,cap,top=F('.35'),F('.81'),F('2.165'),F('2.1714863013')
 A,B=rational(law)
 H=prodpoly(B,[F(1,4),F(-1,4)])
 sign=add(scale(B,cap**2),scale(A,-1))
 def split(u,v,depth=0):
  if min(u)>0 or (min(v)>hmin and max(v)<hmax):return 1
  assert depth<50
  return sum(split(x,y,depth+1) for x,y in zip(half(u),half(v)))
 print('exact speed or h bracket',law,float(cap),float(hmin),float(hmax),split(bern(sign,len(A)-1),bern(H,len(A)-1)))
 assert F(82,49)**2>hmax/hmin
 upper=max(top*(1-F(1,800)),top-(top-cap)*F(43,100)*F(38,100))
 print('oblique strict upper',law,float(upper))
 return float(upper)
def est(law,axis):
 n=np.array(axis,dtype=float)
 n/=np.linalg.norm(n)
 # uniform tilt scan, optimize each axis independently
 p=np.linspace(0,pi,4097)
 h,d=symbol(law,p)
 def speed(v):
  a,b=symbol(law,v)
  return n@b/(2*sqrt(sum(a))) if sum(a)>0 else 0.
 best=-1.
 for beta in np.geomspace(.01,100,800):
  indexes=np.array([np.argmax(w*abs(d)-beta*h) for w in n])
  v=p[indexes]*np.sign(d[indexes])
  val=speed(v)
  if val>best:best=val;start=v
 res=minimize(lambda x:-speed(x),start,method='BFGS',tol=1e-12)
 print(law,axis,'achieved',-res.fun,'p',*res.x)
 return -res.fun
for law in ['L3','L7']:
 upper=certificate(law)
 for axis in [(1,0,0),(1,1,0),(1,1,1),(2,1,0),(4,2,1),(3,2,1),(5,1,1)]:
  value=est(law,axis)
  if axis[0] in (2,4):assert value<upper
