from pathlib import Path
import math,cmath,sys,json
sys.path[:0]=['../../round107/stability','../../round111/envelope']
import diagnostic as dg
from cell import K,h,C,g,U,b,G,T,tr,fp
from diagnostic import D,fit,coefficients,invariants
a0=1.5*(1+K*h*h)
H=math.sqrt(a0*G/b)
def trace4(l):
 a,u,*_=fit0
 x,y=[2+(v.ln()/5-D('.8')-l)/25 for v in (a,u)]
 return (x*x-1)*(y*y-1)-2*x*y+1
fit0=fit(D(0))
def crossing():
 lo=D(0);hi=D('.001')
 for _ in range(125):
  m=(lo+hi)/2
  if trace4(m)+trace4(dg.C-m)>0:lo=m
  else:hi=m
 return (lo+hi)/2
l0=crossing()
z0=trace4(l0)
theta=math.acos(float(z0/2))
def temporal(l,s):
 M=T(l)
 x=1.
 y=(s*cmath.exp(-1j*theta)-M[0][0])/M[0][1]
 out=[]
 for u in U:
  out.append(x)
  x,y=(2+h*h*(fp(u)-l))*x-y,x
 assert abs(x-s*cmath.exp(-1j*theta))<1e-10
 return [v/math.sqrt(sum(abs(a)**2 for a in out)) for v in out]
e0=temporal(float(l0),1);e1=temporal(float(dg.C-l0),-1)
m=abs(sum(l.conjugate()*r*.2*y/u for l,r,y,u in zip(e0,e1,g,U)))
k0=math.sqrt(float(l0)/a0)
def trace_deriv(l):
 eps=D('1e-12')
 return float((trace4(l+eps)-trace4(l-eps))/(2*eps))
v0,v1=[-trace_deriv(l)*2*a0*k0/(8*h*math.sin(theta)) for l in [l0,dg.C-l0]]
nu=m*H/(2*a0*k0)
def local(phi):
 # The polynomial in the spatial eigenvalue has degree at most eight.
 # Interpolate its coefficients in decimal arithmetic to avoid cancellation near a repeated root.
 coeff=coefficients(fit(D(str(phi))))
 poly=[D(0) for i in range(9)]
 for j in range(-4,5):
  t=D(j)/100
  delta,_,_,s=invariants(coeff,l0+t)
  p=[((2*z0-s)**2-delta)/4]
  for n in range(-4,5):
   if n==j:continue
   x=D(n)/100
   p=[(a-x*b)/(t-x) for a,b in zip([0]+p,p+[0])]
  poly=[a+c for a,c in zip(poly,p)]
 poly=list(map(float,poly))
 def f(l):return sum(t*l**i for i,t in enumerate(poly))
 l=-1j*m*abs(phi)
 for _ in range(12):l-=f(l)/sum(i*t*l**(i-1) for i,t in enumerate(poly) if i)
 lam=float(l0)+l
 k=cmath.sqrt(lam/a0)
 for _ in range(8):
  F=6*(cmath.sin(k/2)**2+K*cmath.sin(h*k/2)**2)-lam
  k-=F/(3*(cmath.sin(k)+h*K*cmath.sin(h*k)))
 return dict(phi=phi,lambda_shift=[l.real,l.imag],k=[k.real,k.imag],lambda_error=-l.imag/(m*abs(phi))-1,k_error=-k.imag*H/(abs(phi)*nu)-1,residual=abs(f(l)))
def integrate(n,end,fn,x,y):
 h=end/n
 for j in range(n):
  t=j*h
  a,b=fn(t,x,y)
  c,d=fn(t+h/2,x+h*a/2,y+h*b/2)
  e,f=fn(t+h/2,x+h*c/2,y+h*d/2)
  k,l=fn(t+h,x+h*e,y+h*f)
  x+=h*(a+2*c+2*e+k)/6
  y+=h*(b+2*d+2*f+l)/6
 return x,y
def radial(X,step):
 def fun(t,u,v):
  x=X+t
  r=cmath.exp(-2j*t)
  a=nu/x+1j/(8*x*x)
  return a*(u+v*r),-a*(v+u*r.conjugate())
 y0=1j*nu/(2*X)
 u,v=integrate(round(X/step),X,fun,1-y0,y0)
 growth=abs(u+v*cmath.exp(-2j*X))/math.sqrt(2)
 return dict(X=X,step=step,gain=growth,expected=2**(nu-.5),error=growth/2**(nu-.5)-1)
def detuned(d,N):
 def fun(t,u,v):
  a=nu*cmath.exp(1j*d*t)/(1+t)
  return a*v,a.conjugate()*u
 u,v=integrate(N,1,fun,1.,0.)
 return dict(slip=d,steps=N,first=abs(u),second=abs(v),flux=abs(u)**2-abs(v)**2)
if __name__=='__main__':
 alt=.00344651*H/math.sqrt(v0*v1)
 p=dict(crossing=float(l0),theta=theta,k0=k0,v0=v0,v1=v1,b=b,field_coeff=H,m=m,nu=nu,fromtemporal=alt)
 print(p)
 tests=[local(s*a) for a in [.04,.004,.0004,.00004] for s in [1,-1]]
 radius=[radial(X,h) for X in [1000,4000,16000] for h in [.5,.25]]
 widths=[detuned(d,n) for d in [0,5,50,500] for n in [4096,8192]]
 for r in tests+radius+widths:print(r)
 Path('results.json').write_text(json.dumps(dict(parameters=p,pencil=tests,shells=radius,pulses=widths),indent=1,allow_nan=False)+'\n')
