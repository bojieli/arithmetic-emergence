from math import pi
import numpy as np,json
l,w=np.polynomial.legendre.leggauss(20)
l=(l+1)/2;w=w/2
# α=1. Parameters are β, c, extra quadratic speed coefficient and exact target flag.
models={'no_bending':(0.,0.,0.,False),'equal_energy':(1.,0.,0.,False),
        'linear':(2.,0.,0.,False),'light2':(2.,-.25,0.,False),
        'rod2':(2.,-.5,0.,False),'excess':(3.,0.,0.,False),
        'quadratic':(2.,0.,.25,False),'engineered':(2.,0.,0.,True)}
def coeff(q,params):
 d,c,h,exact=params
 t=np.tanh(q)
 if exact:
  assert np.max(abs(t))<.25 # all tests stay inside the unchanged region
  u=np.sin(q/2);dc=.5*np.cos(q/2)
  n=np.log1p(u)-np.log1p(-u);s=2*np.log1p(-u)
  return .5*(n-3*s),.5*(n+3*s),.5*(n+s),dc*(1/(1+u)+3/(1-u))
 return (d-c)*t+h*t*t,(1-d+c)*t-h*t*t,c*t,(d+2*h*t)*(1-t*t)
def chi(q,params):
 return q*sum(z*np.exp(coeff(q*x,params)[2])for x,z in zip(l,w))
def background(phi,params):
 q=phi.copy()
 for i in range(6):
  C=coeff(q,params)[2]
  q=q-(chi(q,params)-phi)*np.exp(-C)
 assert np.max(abs(chi(q,params)-phi))<1e-14
 return q
def ray(x,par,nodes):
 z,v=np.polynomial.legendre.leggauss(nodes)
 sine=np.sin((z+1)*pi/4)
 q=-x*sine
 for _ in range(7):
  A,B,C,der=coeff(q,par);f=x*sine*np.exp(-A-C)
  q=q-(chi(q,par)+f)/(np.exp(C)-der*f)
 A,B,C,der=coeff(q,par);f=x*sine*np.exp(-A-C)
 assert max(abs(chi(q,par)+f))<1e-13
 a=f*der*np.exp(-C)
 assert max(a)<1
 return float((pi/2)*np.dot(v,a/(1-a)))
def gr(x):
 z,v=np.polynomial.legendre.leggauss(96);sine=np.sin((z+1)*pi/4)
 u=x*sine
 for _ in range(12):u=x*sine*(1+u/2)**3/(1-u/2)
 h=u*(1.5/(1+u/2)+.5/(1-u/2))
 return float((pi/2)*np.dot(v,h/(1-h)))
def extrapolate(x,ys):
 # normalized bending at x and two halvings. Differentiate the quadratic interpolant at zero.
 m=x[-3:]
 c=np.linalg.solve(np.array([(1,u/m[0],(u/m[0])**2)for u in m]),ys[-3:]/m)
 return [float(c[0]),float(c[1]/m[0])]
x=2.**(-np.arange(6,14))
reference=np.array(list(map(gr,x)))
print('Schwarzschild reference',extrapolate(x,reference))
assert np.max(abs(np.array(extrapolate(x,reference))-[4,15*pi/4]))<.001
results={}
for name,par in models.items():
 d,c,h,exact=par;angles=np.array([ray(v,par,48)for v in x])
 residual=max(abs(angles-reference))
 err=max(abs(z-ray(v,par,24))for z,v in zip(angles,x))
 predicted=[2*d,pi*(d*d+.5*d*c-h)] if not exact else [4,15*pi/4]
 fit=extrapolate(x,angles)
 assert max(abs(np.array(predicted)-fit))<.001 and err<1e-12
 if exact:assert residual<1e-13
 phi=np.array([-.01,-.005,-.001,.001,.005,.01])
 q=background(phi,par)
 A,B,C,der=coeff(q,par)
 N=np.exp(A+B);S=np.exp(B-C);Z=np.exp(-A-2*B+3*C)
 norms=np.stack([Z*S**3/N-np.exp(-2*A),Z*N*S-np.exp(2*C),Z*N*S**3-np.exp(2*B)])
 assert np.max(abs(norms))<1e-13
 if exact:
  assert max(abs(N-(1+phi/2)/(1-phi/2)))<1e-13
  assert max(abs(S-(1-phi/2)**2))<1e-13
  assert max(abs(Z-1))<1e-13
 def quadratic(f):return float((f[2]+f[3]-2)/(2e-6))
 co=[quadratic(N),quadratic(S),float((Z[3]-Z[2])/.002)]
 print(name,'ray',fit,'target',predicted,'N2 S2 Z1',co,'vs GR',residual,'grid',err)
 results[name]=dict(x=x.tolist(),angles=angles.tolist(),predicted=predicted,fit=fit,reference=reference.tolist(),error=err,field=phi.tolist(),q=q.tolist(),N=N.tolist(),S=S.tolist(),Z=Z.tolist(),co=co)
json.dump(results,open('optics.json','w'),indent=1)
