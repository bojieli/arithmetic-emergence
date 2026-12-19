import sys
exec(open('check.py').read().split('for amp in')[0])
h,dt=map(float,sys.argv[1:])
N=round(100/(5*h));m=np.array([1,2,-1])
off=(m@cell[:3])%5
ii=np.arange(N)[:,None];jj=np.arange(625)
u=(5*ii+off)*h
rng=np.random.default_rng(4041)
X=1+.16*rng.normal(size=625);p=.05*rng.normal(size=625)
for k in [1,2]:
 X=X+.06*(np.cos(2*np.pi*k*u/100)*rng.normal(size=625)+np.sin(2*np.pi*k*u/100)*rng.normal(size=625))
 p=p+.03*(np.cos(2*np.pi*k*u/100)*rng.normal(size=625)+np.sin(2*np.pi*k*u/100)*rng.normal(size=625))
def idx1(a,d):
 target=idx(a,d)
 delta=off+m[a]*d-off[target]
 assert (delta%5==0).all()
 return (((ii+delta//5)%N)*625+target).astype(np.int32)
edges=[(b/625000,idx1(a,j),idx1(a,-j)) for a in range(3) for b,j in zip(w,r)]
def force(X):
 z=X*X
 M=.75*z
 for b,i,j in edges:M-=b*(z.ravel()[i]+z.ravel()[j])
 G=0
 for j,b in [(1,32),(2,14),(4,-1)]:
  G+=b*(2*X-np.roll(X,j,0)-np.roll(X,-j,0))
 return -G/(300*h*h)-X*M/2
# compare discrete force to fully expanded gradient pairs
G=0
for a in range(3):
 for j,b in [(5,16),(10,-1)]:
  G+=b*(2*X-X.ravel()[idx1(a,j)]-X.ravel()[idx1(a,-j)])
np.testing.assert_allclose(G,32*(2*X-np.roll(X,1,0)-np.roll(X,-1,0))+14*(2*X-np.roll(X,2,0)-np.roll(X,-2,0))-(2*X-np.roll(X,4,0)-np.roll(X,-4,0)),atol=1e-12)
a=force(X)
def obs(t):
 k=2*np.pi*np.fft.fftfreq(N,5*h)[:,None]
 for align in [1,0]:
  def sample(z,d=0):
   return np.fft.ifft(np.fft.fft(z,axis=0)*np.exp(-1j*k*off*h*align)*(1j*k)**d,axis=0).real
  q=sample(X);v=sample(p);du=sample(X,1)
  box=6*sample(X,2)-sample(a)
  rho=np.sqrt(avg(q*q));n=q/rho
  def proj(y):return y-n*avg(y*n)
  K=(6*avg(proj(du)**2)-avg(proj(v)**2))/rho**2
  V=avg(n*n*m0(n*n))/8
  T=-K/rho**2-4*V
  R=-6*(avg(n*box)+rho*K)/rho**3
  y=rho*proj(box);g=proj(n*m0(n*n)/2)
  errors=[norm(y-rho**(2*D/(D-2))*g)/norm(rho**4*g) for D in [3,4,5]]
  print(h,dt,t,align,rho.min(),rho.max(),norm(R-6*T)/norm(6*T),*errors,flush=True)
obs(0)
for _ in range(round(4/dt)):
 p+=dt*a/2;X+=dt*p;a=force(X);p+=dt*a/2
obs(4)
np.save("x%s_%s.npy"%(h,dt),X)
