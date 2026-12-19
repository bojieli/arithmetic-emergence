import sys
sys.path.insert(0,'../../round1240/ground')
import solve as weak
from solve import *
from scipy.integrate import cumulative_simpson
from functools import lru_cache
r0,U0,A0,A1=np.loadtxt('../../round1240/ground/profile.txt').T
target=simpson(r0**2*np.array([A0,A1])**2,x=r0)
_,_,_,L,eps=np.loadtxt('../../round1240/ground/params.txt')
@lru_cache(None)
def initial():return weak.solve()
def equilibrium(X=44,tol=2e-9,scale=1.):
 # Reuse dimensionless units of R1240.
 N=target*scale/(L**3*eps**2)
 def eq(x,y,p):
  u,w,g,a,b,h,I,J=y
  r=np.where(x>0,x,1.)
  rho=1-.5*eps*g/r
  V=g/r*(1-.25*eps*g/r)
  return np.array([a,b,h,(p[0]-V)*u,(p[1]-mu[1]*V)*w,-rho*(u*u+mu[1]*w*w)/r,u*u,w*w])
 def bc(l,r,p):return np.r_[l[:3],l[6:],r[:2],r[5],r[6:]-N]
 x=np.linspace(0,X,601)
 z=initial()
 y=z.sol(np.minimum(x,z.x[-1]))[:6]
 y[:,x>z.x[-1]]=np.array([0.,0.,z.y[2,-1],0.,0.,0.])[:,None]
 y=np.vstack([y,cumulative_simpson(y[:2]**2,x=x,axis=-1,initial=0)])
 sol=solve_bvp(eq,bc,x,y,p=[1.,z.p[0]],tol=tol,max_nodes=24000)
 assert sol.success,sol.message
 return sol
def evaluate(sol,r):
 x=r/L
 y=sol.sol(np.minimum(x,sol.x[-1]))
 f=y[:3]/np.where(x>0,x,1.)
 f[:,x==0]=y[3:6,x==0]
 f[:2,x>=sol.x[-1]]=0.
 return f*np.array([eps,eps,eps/2])[:,None]
def freq(sol):return np.sqrt(m2-B*sol.p/L**2)
if __name__=='__main__':
 sol=equilibrium()
 w=freq(sol)
 a,b,u=evaluate(sol,r0)
 print(target,sol.p,w,a[0],b[0],u[0],u[-1]*r0[-1],sol.x.size)
 print('norm',simpson(r0**2*np.array([a,b])**2,x=r0))
 np.savetxt('profile.txt',np.array([r0,u,a,b]).T,fmt='%.17g')
 length=L/np.sqrt(sol.p[0])
 np.savetxt('params.txt',[[*w,r0[-1]*u[-1],length,B/(m2[0]*length**2)]],fmt='%.17g')
