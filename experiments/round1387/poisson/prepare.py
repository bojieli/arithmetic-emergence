from ground import *
from pathlib import Path
import shutil
src=Path('../../round1370/lifetime')
r=np.arange(8193)/8
a,b=np.loadtxt(src/'profile.txt').T[2:]
def norm(y):return simpson((y*r)**2,x=r)
base=norm(a)+mu[1]*norm(b)
for pct in [100,60,50,45,40,35,30,25]:
 beta=pct/100
 def generate(n,tol):
  sol=solve(n,tol,beta)
  assert np.all(sol.y[:2,1:-1]>0)
  L=(B/m2[0])**2*sol.y[2,-1]/base
  eps=B/(L*L*m2[0])
  w=np.sqrt(m2-B/L**2*np.array([1.,sol.p[0]]))
  x=r/L
  z=sol.sol(np.minimum(x,sol.x[-1]))
  y=z[:3]/np.where(x>0,x,1.)
  y[:,0]=z[3:6,0]
  y[:2,x>=sol.x[-1]]=0
  A,C,U=y*np.array([eps,eps,eps/2])[:,None]
  assert abs((norm(A)+mu[1]*norm(C))/base-1)<1e-7
  assert abs(norm(C)/norm(b)/beta**2-1)<1e-7
  return np.array([r,U,A,C]).T,np.array([*w,r[-1]*U[-1],L,eps])
 tab,par=generate(40,2e-9)
 t,p=generate(36,1e-8)
 error=max(abs(tab-t).max(),abs(p-par).max())
 print(pct,par,tab[0],error,flush=True)
 assert error<1e-7
 for k,v in [('profile',tab),('params',par[None,:])]:
  f=f'{k}{pct}.txt'
  if pct==100:
   assert abs(np.loadtxt(src/(k+'.txt'))-v).max()<1e-7
   shutil.copyfile(src/(k+'.txt'),f)
  else:np.savetxt(f,v,fmt='%.17g')
