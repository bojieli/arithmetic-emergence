from probe import *
def local(h,step_size,count,seed=12041,evolved=None):
 rng=np.random.default_rng(seed);perm=rng.permutation(n)
 F=G[[0,2]];rev=G[[1,3]];om=.8/h
 mass=np.sqrt((1-np.cos(2*np.pi/5))/4);c=np.sqrt(.95);v=c/np.sqrt(5);gamma=np.sqrt(1.25)
 x=np.arange(-8,9)[:,None]*h;w=12/gamma
 a=.009208151015845567*np.exp(-.5*(x/w)**2)
 theta=V[:,0]*(2*np.pi/5)+x*mass/(2*c)
 X=1+a*np.cos(theta);vel=mass*gamma*a*np.sin(theta)+v*x/w**2*(X-1)
 def D(z):return (z[...,F]-z[...,None,:])/np.sqrt(8)
 def adj(z):return (z[...,0,rev[0]]+z[...,1,rev[1]]-z.sum(-2))/np.sqrt(8)
 def grad(z):return (np.roll(z,-1,axis=2)-z)/h
 def feature(x):return .5*D(grad(x)**2)
 def rhs(state):
  x,w,z,p=state
  Y=z+feature(x)
  stress=grad(x)*(.95+adj(Y))
  acc=(stress-np.roll(stress,1,axis=2))/h-.5*x*adj(D(x*x))
  return w,acc,om*p,-om*Y
 def shift(s,k,dt):return tuple(a+dt*b for a,b in zip(s,k))
 def step(s,dt):
  a=rhs(s);b1=rhs(shift(s,a,dt/2));c1=rhs(shift(s,b1,dt/2));d=rhs(shift(s,c1,dt))
  return tuple(x+dt/6*(j+2*l+2*m+n) for x,j,l,m,n in zip(s,a,b1,c1,d))
 if evolved is not None:X,vel,z,p=evolved
 mid=len(X)//2
 xx=np.broadcast_to(X,(4,4,len(X),n)).copy()
 xx[:,:,mid,:]+=step_size*t[:,None,None]*b[:,np.argsort(perm)]
 z0=-feature(X[None,None,:,:]);W=np.broadcast_to(vel,xx.shape)
 truth=4*np.eye(n)-8*M[np.ix_(perm,perm)]
 if evolved is None:
  z=z0+rng.uniform(-.05,.05,z0.shape);p=0*z
 assert z.shape==z0.shape
 s=(xx,W,z,p)
 def read(x):return x[:,:,mid,:][:,:,perm]
 factor=(1+2/h**4)*step_size**3
 f=read(rhs(s)[1])
 out,ok,d=infer(f/factor)
 print('instant',h,step_size,count,ok,d,flush=True)
 assert np.array_equal(out,truth)
 def test(accel,dt,coeff,method):
  exact=[]
  for noise in [0,1e-11,1e-10,1e-9]:
   trials=1 if not noise else 20
   successes=0
   for trial in range(trials):
    a=accel+sum(k*rng.uniform(-noise,noise,f.shape) for k in coeff)/dt**2
    out,ok,d=infer(a/factor)
    successes+=int(np.array_equal(out,truth))
   if evolved is not None and method=="forward" and noise<=1e-10:assert successes==trials
   exact.append(successes)
  print(h,step_size,count,dt,method,*exact,'raw integer error',abs(np.einsum('i,ijk->jk',weights,accel-f)*16*127/(b*factor)).max(),flush=True)
 for tfrac in ([.02] if evolved is not None else [.001,.005,.02]):
  dt=tfrac*h
  def frames(sign,nframes):
   now=s
   for _ in range(nframes):
    for j in range(count):now=step(now,sign*dt/count)
    yield read(now[0])
  forward=[read(xx),*frames(1,4)]
  coeff=np.array([35,-104,114,-56,11])/12
  test(sum(c*x for c,x in zip(coeff,forward))/dt**2,dt,coeff,'forward')
  test((forward[1]-2*forward[0]+next(frames(-1,1)))/dt**2,dt,[1,-2,1],'center')
if __name__=="__main__":
 for h,u in [(.5,1),(.5,.5),(.25,.25),(1,1)]:
  for count in [1,4]:local(h,u,count)
