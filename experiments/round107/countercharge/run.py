import math,cmath,random,json
from itertools import product
from pathlib import Path
from math import fsum,tau,log
h=.2;kappa=.20890894205034952;floor=1e-100
def U(x):return .5*x*x*(1-.1*log(max(x*x,floor)))+.05*max(0,x*x-floor)
def F(x):return x*(-1+.1*log(max(x*x,floor)))
def modes(v):
 n=len(v)
 return tuple((2/n)*sum(x*cmath.exp(-1j*j*tau*k/n) for k,x in enumerate(v)) for j in [1,2])
def wave(mu,a,b,q):
 A=a*cmath.exp(1j*q);B=b*cmath.exp(2j*q)
 return mu+A.real+B.real,-A.imag-2*B.imag
def torque(a,b,v):
 r,s=modes([F(x) for x in v])
 return -h*((a.conjugate()*r).imag+2*(b.conjugate()*s).imag)
def direct():
 rng=random.Random(151)
 I=list(product(range(10),range(10),range(20)))
 def offset(i,a,d):
  j=list(i);j[a]=(j[a]+d)%[10,10,20][a]
  return tuple(j)
 def array():
  return {i:[(-1)**sum(i)*84.8+rng.uniform(-20,20) for _ in range(5)] for i in I}
 u,p=array(),array()
 def step(u,p,linear=False):
  v={}
  for i in I:
   v[i]=[2*x-y+h*h*((-.3*x if linear else F(x))+sum((kappa if abs(d)==1 else 1.)*(u[offset(i,a,d)][(k+(i[0]*d if a==1 else 0))%5]-x) for a in range(3) for d in [-1,1,-5,5])) for k,(x,y) in enumerate(zip(u[i],p[i]))]
  return v
 def Q(u,p):
  return fsum(j*(x.conjugate()*y).imag/h for i in I for j,(x,y) in enumerate(zip(modes(u[i]),modes(p[i])),1))
 def shift(u,r):return {i:q[r:]+q[:r] for i,q in u.items()}
 v=step(u,p);lin=step(u,p,True)
 def check(r):
  ref=shift(v,r)
  return max(abs(x-y) for i,row in step(shift(u,r),shift(p,r)).items() for x,y in zip(row,ref[i]))
 cov=max(check(r) for r in range(5))
 assert cov==0
 source=[];deriv=[];approx=[];eps=1e-5
 for i in I:
  mu=fsum(u[i])/5;a,b=modes(u[i])
  source.append(torque(a,b,u[i]))
  for k in range(5):
   q=tau*k/5
   x,d=wave(mu,a,b,q)
   deriv.append(-2*h*F(x)*d/5)
   approx.append(h*(U(wave(mu,a,b,q+eps)[0])-U(wave(mu,a,b,q-eps)[0]))/(5*eps))
 change=Q(v,u)-Q(u,p)
 scale=fsum(map(abs,source))
 r=dict(update=change,torque=fsum(source),derivative=fsum(deriv),finite_difference=fsum(approx),scale=scale,
  error=max(abs(fsum(w)-change) for w in (source,deriv))/scale,finite_error=abs(fsum(approx)-change)/scale,
  symmetry_error=cov,linear_error=abs(Q(lin,u)-Q(u,p))/scale)
 assert r['error']<1e-11 and r['finite_error']<1e-6 and r['linear_error']<1e-11
 return r

def quadrature(mu,a,b):
 # Fourier coefficients of the original potential, evaluated independently.
 n=4096
 w=[U(wave(mu,a,b,tau*k/n)[0]) for k in range(n)]
 deriv={j:-2*j*fsum(-x*math.sin(tau*j*k/n) for k,x in enumerate(w))/n for j in range(5,321,5)}
 out=[]
 for m in (5,10,20,40,80):
  z=[wave(mu,a,b,tau*k/m) for k in range(m)]
  x=torque(a,b,[s for s,d in z])
  y=-2*h*fsum(F(s)*d for s,d in z)/m
  g=2*h*fsum(v for j,v in deriv.items() if j%m==0)
  scale=2*h*fsum(abs(F(s)*d) for s,d in z)/m
  out.append(dict(n=m,torque=x,direct=y,Fourier=g,scale=scale,direct_error=abs(x-y)/scale,fourier_error=abs(y-g)/scale,fraction=abs(x)/scale))
  assert out[-1]['direct_error']<1e-9
 if mu>abs(a)+abs(b):
  assert max(x['fourier_error'] for x in out)<1e-9 and out[-1]['fraction']<1e-10
 return out
def observed(i):
 a=json.loads(Path('../../round103/periodic/results.json').read_text())[str(i)]
 y=a['series']
 d=[(x['J']-y[0]['J'],x['J2']-y[0]['J2']) for x in y[1:]]
 aa=fsum(u*u for u,v in d);bb=fsum(v*v for u,v in d);ab=fsum(u*v for u,v in d)
 hi=.5*(aa+bb+math.hypot(aa-bb,2*ab));lo=(aa*bb-ab*ab)/hi
 u,v=d[7];x,z=d[-1]
 j=a['quarters'][-1]
 return dict(amp=a['amp'],Q=[r['J']+2*r['J2'] for r in y],change=x+2*z,det_mid_end=u*z-v*x,singular=[math.sqrt(hi),math.sqrt(max(0,lo))],
    late_source=j['source']+2*j['source2'],net_outward=j['net']+2*j['net2'])
if __name__=='__main__':
 z=dict(check=direct(),sampling=[quadrature(*s) for s in [(84.8,14+7j,3-5j),(84.8,25-10j,9+15j),(4.,14+7j,3-5j)]],observed=[observed(i) for i in (0,5)])
 Path('results.json').write_text(json.dumps(z,indent=2)+'\n')
 print(z['check'])
 for y in z['sampling']:print([r['fraction'] for r in y],max(r['fourier_error'] for r in y))
 for y in z['observed']:print(y)
