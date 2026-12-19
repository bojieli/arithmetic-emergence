from run import *
w=.394591845
x,y,z=np.indices((5,5,5))
s=1
def M(X,cmp):
 B=(4*X-np.roll(X,1,1)-np.roll(X,-1,1)-X[:,x,(y+1)%5,(z+x)%5]-X[:,x,(y-1)%5,(z-x)%5])
 def step(i):return 2*X-np.roll(X,i,0)-np.roll(X,-i,0)
 d=step(1)
 if cmp:
  c=step(2)
  d=c+(d-c).mean(3,keepdims=True)
 return (B+d)/8
def force(X,cmp):return X*M(X**2,cmp)/2
def tangent(X,v,cmp):return v*M(X**2,cmp)/2+X*M(X*v,cmp)
def radial(fam,k,cmp):
 r=np.arange(141)
 A=profile(fam,w,r)
 dt=2*np.pi/(100*w)
 v=(np.cos(2*np.pi*np.arange(5)*k/5)[:,None,None,None,None]*np.ones((1,5,5,5,1)))*(r*np.exp(-.5*(r/15)**2))
 v[...,-1]=0
 d=.6*np.maximum((r-r[-1]+28)/28,0)**3
 def acc(t):
  X,_=sample(A,t*w)
  X=np.broadcast_to(X,v.shape)
  r=np.pad(v,((0,0),)*4+((1,1),),mode='constant')
  r[...,0]=-v[...,1];r[...,-1]=-v[...,-2]
  a=np.zeros_like(v)
  a[...,1:-1]=(16*(r[...,1:-3]+r[...,3:-1])-30*r[...,2:-2]-r[...,4:]-r[...,:-4])/12
  return a-tangent(X,v,cmp)
 p=-.5*dt*acc(0)
 for i in range(10):
  p=((1-.5*dt*d)*p+dt*acc(i*dt))/(1+.5*dt*d)
  v+=dt*p
 B=np.load(f'traces/{fam}_{w}_1_140_100_160_{k}_{cmp}_0.npz')['y'][1]
 err=abs((v[0]**2).sum()/B[5]-1)
 assert err<1e-11
 return err
rng=np.random.default_rng(20)
for fam in ('mixed','pure'):
 a=profile(fam,w,np.array([0.,10.,20.]))
 X=np.broadcast_to(sample(a,1.04)[0],(5,5,5,5,3))
 u=rng.standard_normal(X.shape)
 for cmp in (0,1):
  eps=1e-5
  FD=(force(X+eps*u,cmp)-force(X-eps*u,cmp))/(2*eps)
  err=np.linalg.norm(FD-tangent(X,u,cmp))/np.linalg.norm(FD)
  assert err<1e-8
  print(fam,cmp,'FD',err,'ten-step k012',*[radial(fam,k,cmp) for k in range(3)])
