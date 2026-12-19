import numpy as np
from scipy.integrate import solve_bvp,simpson
from pathlib import Path
import sys
sys.path.insert(0,'../../round1240/ground')
from solve import solve,mu,m2,B
base=solve()
x=np.linspace(0,36,601)
ratios=[.125,.25,.5,.75,1.,2.,4.,8.]
start=np.loadtxt('../../round1240/ground/params.txt')
ref=np.loadtxt('../../round1240/ground/profile.txt')
def branch(prev,ratio):
 def eq(x,y,p):
  u,w,g,a,b,h,j=y
  r=np.where(x>0,x,1.)
  return np.array([a,b,h,(1-g/r)*u,(p[0]-mu[1]*g/r)*w,-(u*u+mu[1]*w*w)/r,ratio*u*u-w*w])
 def bc(l,r,p):return np.array([l[0],l[1],l[2],l[6],r[0],r[1],r[5],r[6]])
 init=prev.sol(x)
 scale=np.sqrt(ratio*simpson(init[0]**2,x=x)/simpson(init[1]**2,x=x))
 init[[1,4]]*=scale
 init[[0,1,3,4]]*=np.sqrt(prev.y[2,-1]/simpson(init[0]**2+mu[1]*init[1]**2,x=x))
 sol=solve_bvp(eq,bc,x,init,p=prev.p,tol=2e-9,max_nodes=30000)
 assert sol.success and sol.y[:2].min()>-1e-10,sol.message
 return sol
for indices in [[4,3,2,1,0],[5,6,7]]:
 sol=base
 for i in indices:
  ratio=ratios[i]
  if i!=4:sol=branch(sol,ratio)
  L=start[3]*sol.y[2,-1]/base.y[2,-1]
  eps=B/(L*L*m2[0])
  f=np.sqrt(m2-B/L**2*np.array([1.,sol.p[0]]))
  r=ref[:,0];t=r/L;z=sol.sol(np.minimum(t,36))
  y=z[:3]/np.where(t>0,t,1.)
  y[:,0]=z[3:6,0];y[:2,t>=36]=0
  a,b,u=y*np.array([eps,eps,eps/2])[:,None]
  result=np.column_stack((r,u,a,b))
  actual=simpson((b*r)**2,x=r)/simpson((a*r)**2,x=r)
  print(i,ratio,L,f,actual,r[-1]*u[-1],abs(result-ref).max() if i==4 else '',flush=True)
  assert abs(actual/ratio-1)<1e-8 and abs(r[-1]*u[-1]-start[2])<1e-10
  if i==4:assert abs(result-ref).max()<1e-10
  np.savetxt(f'params{i}.txt',[[*f,r[-1]*u[-1],L,eps]],fmt='%.17g')
  np.savetxt(f'profile{i}.txt',result,fmt='%.17g')
