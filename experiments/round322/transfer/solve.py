from calc import *
from scipy.special import j1,roots_legendre,expit
from scipy.fft import dst
from scipy.optimize import brentq
import warnings
c=math.sqrt(alpha*(1+K0));m2=4*alpha*K0
radii=c*np.array(times)
def masses(tag):
 lam,P=eig(tag,np.array([0]),np.array([0]),1,1)
 m2s=alpha*K0*lam.ravel();w=P.ravel()
 assert abs(w.sum()-1)<1.e-12 and abs(m2s@w-m2)<1.e-12
 return np.sqrt(m2s),w
def base(x,end=50.):
 st=38.
 a=np.maximum(x-st,1.e-14);b=np.maximum(end-x,1.e-14)
 g=np.exp(-.5*(x/18)**2)
 S=expit((end-st)*(1/a-1/b))
 ds=-S*(1-S)*(end-st)*(a**-2+b**-2)
 return g*S,g*(ds-x/18**2*S)
def pulse(x,j,h):
 r=radii[j]
 s=(x-r)/h
 u=np.maximum(1-s*s,1.e-15)
 b=np.exp(1-1/u)
 return b*s*(h/r),b*(1-2*s*s/u**2)/r
def response(tag,h,order=160):
 m,w=masses(tag)
 points,weights=roots_legendre(order)
 A=np.zeros((8,9))
 for i,(t,r0) in enumerate(zip(times,radii)):
  cuts=[0.,r0]+[x for r in radii for x in (r-h,r+h) if 0<x<r0]
  cuts.sort()
  x=np.concatenate([a+(points+1)*.5*(b-a) for a,b in zip(cuts,cuts[1:])])
  z=np.concatenate([weights*.5*(b-a)/r0 for a,b in zip(cuts,cuts[1:])])
  d=np.sqrt(1-(x/r0)**2)
  kernel=(w*m*t)@j1(np.outer(m*t,d))/d
  x=np.r_[x,r0];z=np.r_[-z*kernel,1.]
  for j,(v,r) in enumerate([base(x)]+[pulse(x,k,h) for k in range(8)]):
   A[i,j]=(v+x*r)@z
 return A
def profile(x,h,a,end):
 v,r=base(x,end)
 for j,b in enumerate(a):
  y,z=pulse(x,j,h);v+=b*y;r+=b*z
 return v,r
def energy(h,a,end):
 z,w=roots_legendre(240)
 cuts=sorted(set([0.,38.,50.,end]+[v for r in radii for v in (r-h,r+h)]))
 x=np.concatenate([l+.5*(z+1)*(r-l) for l,r in zip(cuts,cuts[1:])])
 W=2*np.pi*x**2*np.concatenate([.5*(r-l)*w for l,r in zip(cuts,cuts[1:])])
 v,r=profile(x,h,a,end);v0,r0=base(x)
 def E(v,r):return float(W@(m2*v**2+c*c*r**2))
 E0=E(v0,r0)
 return dict(E0=E0,change=E(v,r)/E0-1,perturbation=E(v-v0,r-r0)/E0,grad_energy=E(0,r-r0)/E(0,r0),base_gradient=E(0,r0))
def extrema(h,a,end):
 x=np.linspace(0,53,200001)
 v,r=profile(x,h,a,end);v0,r0=base(x)
 y=(1+np.sqrt(7))/2
 bound=np.exp(-y)*(2*y+2*y*y-1)
 b=np.abs(a)/radii
 m=np.minimum(-base(radii-h)[1],-base(radii+h)[1])
 return dict(peak=float(np.max(abs(v-v0))),peak_grad=float(np.max(abs(r-r0))),base_grad=float(np.max(abs(r0))),max_derivative=float(np.max(r)),min_value=float(np.min(v)),shell_grad_bound=float(np.max(b*bound)),margin=float(np.min(m-b*np.where(a>0,1.,bound))))
def modes(tag,h,a,end,N):
 # u=rF on the half-line. u'(0,t) is the desired radial center amplitude.
 x=np.arange(1,N)*(96./N);k=np.arange(1,N)*np.pi/96
 F=profile(x,h,a,end)[0]
 W=k*dst(x*F,type=1)/N
 m,p=masses(tag)
 scale=np.sqrt(m[:,None]**2+(c*k)**2)
 return np.array([p@(np.cos(t*scale)@W) for t in times])
def run():
 out={}
 for h in (1.,.5,.25,.125):
  pos=response('01234',h)[:,0]
  neg=response('01034',h)
  U=neg[:,1:];assert np.max(abs(np.triu(U,1)))==0
  a=np.linalg.solve(U,pos-neg[:,0])
  fine=response('01034',h,280);target=response('01234',h,280)[:,0]
  resid=np.max(abs(fine[:,0]+fine[:,1:]@a-target))
  before=energy(h,a,50.)
  end=brentq(lambda e:energy(h,a,e)['change'],45,55)
  cost=energy(h,a,end)
  shapes=extrema(h,a,end)
  errs=[]
  for N in (8192,16384,32768):
   p=modes('01234',h,np.zeros(8),50.,N)
   q=modes('01034',h,a,end,N)
   errs.append([float(np.max(abs(p-target))),float(np.max(abs(q-target))),float(np.max(abs(p-q)))])
  print('h',h,'coeff',a,'unadjusted',before,'end',end,'cost',cost,'shape',shapes,'errors',errs,flush=True)
  out[str(h)]=dict(coeff=a.tolist(),target=target.tolist(),raw=neg[:,0].tolist(),diagonal=np.diag(U).tolist(),residual=float(resid),before=before,end=end,cost=cost,shape=shapes,errors=errs)
 Path('witness.json').write_text(json.dumps(out,indent=1))
if __name__=='__main__':run()
