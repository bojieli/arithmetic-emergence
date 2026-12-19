import numpy as np,sys,json,math
from pathlib import Path
from config import *
N=600;M=N//5
tx=np.arange(M)*2*np.pi/M
ty=np.arange(N)*2*np.pi/N
tz=np.arange(N//2+1)*2*np.pi/N
def matrix(hops):
 out=np.zeros((M,N,5,5),dtype=complex)
 for d,g in hops:
  for i in range(5):
   out[:,:,i,i]+=g*(4-2*np.cos(d*(ty+2*np.pi*i/5)))
   for a in [d,-d]:
    out[:,:,i,(i+a)%5]-=g*np.exp(1j*tx[:,None]*((i+a)//5))
 return out
def wterm(hops):
 return sum(g*(2-2*np.cos(d*tz)) for d,g in hops)
H=[(1,K),(5,1.)];R=[(1,.8*K),(4,.2*K)]
L,U=np.linalg.eigh(matrix(H))
V=np.swapaxes(U.conj(),-1,-2)
B=matrix(R)
wb=wterm(R);wl=wterm(H)
def study(p):
 high=p['high'];width=p['width'];am=p['amp']
 _,_,re,im,cell=mode(1,high,1)
 x=np.arange(N);x=np.minimum(x,N-x)
 rad=x*x;xy=rad[:,None]+rad
 env=np.empty((N,N,N))
 axes=np.zeros_like(env[0])
 for i in range(N):
  r=.2*np.sqrt(xy+i**2 if i<=N//2 else xy+(N-i)**2)/width
  env[i]=am*cell[i%5]*np.exp(-.5*r*r)*np.where(r<2.5,1,np.where(r>3,0,.5+.5*np.cos(2*np.pi*(r-2.5))))
  if high:env[i]*=np.where((x[:,None]+x+i)%2,-1.,1.)
 sf=np.fft.rfftn(env.reshape(M,5,N,N),axes=(0,2,3),norm='ortho').transpose(0,2,1,3)
 del env
 s=np.ones(N//2+1)*2;s[0]=s[-1]=1
 accum=np.zeros(8)
 max_angle=0.;min_angle=4
 for i in range(M):
  y=sf[i]
  z=V[i]@y
  weight=np.abs(z)**2*s
  lam=L[i,:,:,None]+wl
  a,b,c,d=1.,0.,0.,1.
  for k in range(4):
   g=2+.04*(fp(k)-lam)
   a,b,c,d=g*a-c,g*b-d,a,b
  t=np.arccos(.5*(a+d))
  assert np.isfinite(t).all() and np.all(b<0)
  low=-(np.sin(t)/b)
  rr=(np.cos(t)-a)/b
  plus=weight*((im+low)**2+(re-rr)**2)/(4*low*.2)
  minus=weight*((im-low)**2+(re-rr)**2)/(4*low*.2)
  omega=t/.8
  max_angle=max(t.max(),max_angle);min_angle=min(t.min(),min_angle)
  accum+=[weight.sum(),(lam*weight).sum(),np.sum(((B[i]@y+y*wb)*y.conj()).real*s),plus.sum(),minus.sum(),(omega*plus).sum(),(omega*minus).sum(),(lam**2*weight).sum()]
 mass,bare,bond,jp,jm,ep,em,second=accum*.004
 err=max(abs(mass/p['square']-1),abs(bare/p['bare']-1),abs(bond/p['bond']-1),abs(2*(jp-jm)/p['action']-1))
 assert err<1e-8,err
 out=dict(error=err,min_angle=min_angle,max_angle=max_angle,mass=mass,bare=bare,bond=bond,Jplus=jp,Jminus=jm,Eplus=ep,Eminus=em,E=ep+em,second=second)
 print(width,high,out,file=sys.stderr,flush=True)
 return out
v=json.loads(Path('initial.json').read_text())
print(json.dumps([study(c) for c in v],indent=2))
