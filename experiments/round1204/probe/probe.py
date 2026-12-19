from pathlib import Path
import sys,numpy as np
sys.path.insert(0,'../../round600/abelian')
from bands import make,kernels,graph
M,C=make(1)
V,G=graph(1)
n=len(M);ids=np.arange(1,n+1,dtype=np.int64)
powers=np.stack([ids**j%127 for j in range(1,5)])
b=np.sqrt(1+powers/127.)
scale=.125
t=scale*np.array([-2,-1,1,2]);weights=np.array([-1,2,-2,1])/(12*scale**3)
def infer(f):
 cubic=np.einsum('i,ijk->jk',weights,f)
 raw=16*127*cubic/b+4*powers
 q=np.rint(raw).astype(np.int64)%127
 # k e_k = sum (-1)^(i-1) e_(k-i) p_i
 E=[np.ones(n,dtype=np.int64)]
 for k in range(1,5):
  E.append(sum((-1)**(i-1)*E[k-i]*q[i-1] for i in range(1,k+1))*pow(k,-1,127)%127)
 out=sum((-1)**j*E[j][:,None]*ids[None,:]**(4-j) for j in range(5))%127==0
 valid=(out.sum(1)==4).all() and np.array_equal(out,out.T) and not out.trace()
 return out,valid,abs(raw-np.rint(raw)).max()
def direct():
 rng=np.random.default_rng(1204)
 for noise in [0,1e-8,1e-7,1e-6,3e-6]:
  exact=valid=0;mx=0
  for j in range(100):
   perm=rng.permutation(n)
   L=M[np.ix_(perm,perm)]
   X=rng.normal(1,.5,n)+t[:,None,None]*b
   f=rng.normal(size=n)-.5*X*(X**2@L.T)+rng.uniform(-noise,noise,X.shape)
   A,ok,d=infer(f);mx=max(mx,d)
   valid+=int(ok);exact+=int(np.array_equal(A,4*np.eye(n)-8*L))
  print('noise',noise,'valid,exact,max distance',valid,exact,mx)
  if noise<=1e-8:assert exact==100
 X=1+t[:,None,None]*b
 f=-.5*X*(X**2@C.T)
 _,ok,d=infer(f)
 print('Abelian comparator valid',ok,d)
 assert not ok
def moving():
 rng=np.random.default_rng(1204);perm=rng.permutation(n)
 F=G[[0,2]];back=G[[1,3]];h=.5;om=.8/h
 mass=np.sqrt((1-np.cos(2*np.pi/5))/4);c=np.sqrt(.95);v=c/np.sqrt(5);gamma=np.sqrt(1.25)
 x=np.arange(-5,6)[:,None]*h;w=12/gamma
 a=.009208151015845567*np.exp(-.5*(x/w)**2)
 theta=V[:,0]*(2*np.pi/5)+x*mass/(2*c)
 X=1+a*np.cos(theta);vel=mass*gamma*a*np.sin(theta)+v*x/w**2*(X-1)
 def D(z):return (z[...,F]-z[...,None,:])/np.sqrt(8)
 def adj(z):return (z[...,0,back[0]]+z[...,1,back[1]]-z.sum(-2))/np.sqrt(8)
 def grad(z):return (np.roll(z,-1,axis=2)-z)/h
 def feature(x):return .5*D(grad(x)**2)
 def rhs(state):
  x,w,z,p=state
  Y=z+feature(x)
  stress=grad(x)*(.95+adj(Y))
  acc=(stress-np.roll(stress,1,axis=2))/h-.5*x*adj(D(x*x))
  return w,acc,om*p,-om*Y
 def shifted(s,k,dt):return tuple(a+dt*b for a,b in zip(s,k))
 def step(s,dt):
  a=rhs(s);b1=rhs(shifted(s,a,dt/2));c1=rhs(shifted(s,b1,dt/2));d=rhs(shifted(s,c1,dt))
  return s[0]+dt/6*(a[0]+2*b1[0]+2*c1[0]+d[0])
 xx=X+t[:,None,None,None]*b[:,np.argsort(perm)][:,None,:]
 z0=-feature(X[None,None,:,:]);W=np.broadcast_to(vel,xx.shape)
 truth=4*np.eye(n)-8*M[np.ix_(perm,perm)]
 for amp in [0,.05]:
  z=z0+rng.uniform(-amp,amp,z0.shape)
  s=(xx,W,z,0*z)
  def read(x):return x[:,:,5,:][:,:,perm]
  f=read(rhs(s)[1])
  assert np.array_equal(infer(f)[0],truth)
  for dt in [.0001,.001,.003,.01,.03,.1]:
   accel=(read(step(s,dt))+read(step(s,-dt))-2*read(xx))/dt**2
   for noise in [0,1e-13,1e-11,1e-9]:
    trials=1 if not noise else 20
    exact=valid=0
    for trial in range(trials):
     a=accel+sum(k*rng.uniform(-noise,noise,f.shape) for k in (1,-2,1))/dt**2
     out,ok,d=infer(a)
     valid+=int(ok);exact+=int(np.array_equal(out,truth))
     if exact and dt==.001 and noise==0:
      L=(4*np.eye(n)-out)/8
      err=max(abs(np.sort(kernels(L)[1][1])-np.sort(kernels(M)[1][1])))/10
      assert err<1e-10
    print('moving',amp,dt,noise,valid,exact,trials,'max accel error',abs(accel-f).max())
    if dt==.001 and not noise:assert exact==1
if __name__=='__main__':direct();moving()
