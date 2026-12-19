import numpy as np
from scipy.integrate import solve_bvp,simpson
x=np.arange(5);U=np.roll(np.eye(5),1,axis=1)
def M(k):return (np.diag(4-2*np.cos(2*np.pi*k*x/5))-U-U.T)/8
B,C,D=M(0),M(2),M(4)
d=np.fromfile('source2/profile20.bin')
m,A,tb=d[:3];vec=d[3:8];n=int(d[8]);psi=d[9:9+n];s=d[9+n:]
def acc(Y,u):
 a=B@((Y*Y+u*u)/2); b=C@(Y*u)
 return Y*a+u*b,u*a+Y*b+u*(D@(u*u))/4
def init(t):
 a=np.arange(n)*.01
 Y=1+np.where(t>a[-1],-m*A/(4*np.pi*np.maximum(t,1)),np.interp(t,a,s))
 u=np.interp(t,a,psi)*np.sqrt(5/m)*vec[:,None]
 return np.vstack([np.tile(Y,(5,1)),u])
def solve(R,tol,amp):
 r=np.linspace(0,R,int(R*2+1));w=m-3/tb*amp**2
 y=init(r*amp)
 y[:5]=1+amp**2*(y[:5]-1);y[5:]*=amp**2
 y=np.vstack([y,np.gradient(y,r,axis=1)])
 def eq(t,y):
  a,b=acc(y[:5],y[5:10]);return np.vstack([y[10:],a,b-w*w*y[5:10]])
 def bc(l,h):return np.r_[l[10:],h[10:15]+(h[:5]-1)/R,h[5:10]]
 sol=solve_bvp(eq,bc,r,y,S=np.diag([0.]*10+[-2.]*10),tol=tol,max_nodes=5000)
 print('solver',amp,R,tol,w,m,sol.status,sol.x.size,sol.rms_residuals.max(),flush=True)
 assert sol.success
 r=np.linspace(0,R,int(20*R+1));Y,u,dY,du=np.split(sol.sol(r),4)
 def integral(v):return simpson(4*np.pi*r*r*v.mean(0),x=r)
 a=(Y*Y+u*u)/2
 V=(a*(B@a)+Y*u*(C@(Y*u))+u*u*(D@(u*u))/8)/2
 Q=4*np.pi*R*(1-Y[:,-1].mean())
 E=integral((w*w*u*u+du*du+dY*dY)/2+V)+Q**2/(8*np.pi*R)
 N=w*integral(u*u)
 print('budget',Q,E,N,m*N,1-E/(m*N),E-Q,u.max(),np.sqrt(integral(u*u*r*r)*w/N),flush=True)
 if tol<1.e-7:
  np.savez('sol%.1f.npz'%amp,r=r,Y=Y,u=u,w=w,E=E,N=N)
for amp in [1.,1.2]:
 for R,tol in [(200,1e-7),(300,1e-9)]:solve(R,tol,amp)
