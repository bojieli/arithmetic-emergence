from pathlib import Path
import csv
from scipy.integrate import cumulative_simpson
import numpy as np
old=Path('../../round1249/exact/exact.py').read_text()
exec(old[:old.index("if __name__")].replace('def equilibrium(X=44,tol=2e-9,scale=1.):','def equilibrium(X=44,tol=2e-9,scale=1.,prior=None):').replace(' sol=solve_bvp(eq,bc,x,y,p=[1.,z.p[0]],tol=tol,max_nodes=24000)',' p=[1.,z.p[0]]\n if prior is not None:y,p=prior.sol(x),prior.p\n sol=solve_bvp(eq,bc,x,y,p=p,tol=tol,max_nodes=24000)'))
oldm=m2[1]
newm=(1-np.cos(4*np.pi/5))/4
variants=['norm','source']
def build(mode,X=44,tol=2e-9):
 prior=None
 for m in np.linspace(oldm,newm,18):
  m2[1]=m;mu[1]=m/m2[0]
  scale=np.array([1,oldm/m if mode=='source' else 1])
  s=equilibrium(X,tol=tol if m==newm else 1e-6,scale=scale,prior=prior)
  assert s.y[:2].min()>-1e-8
  prior=s
 return s
def energy(mode,r,a,b,u,w):
 m=np.array([m2[0],oldm if mode=='original' else newm])
 f=np.array([a,b]);rho=1-u
 def integ(y):return cumulative_simpson(r*r*y,x=r,initial=0,axis=-1)
 E=.25*integ(B*np.gradient(f,r,axis=-1,edge_order=2)**2+(m[:,None]*rho**2+w[:,None]**2)*f**2)
 N=integ(f*f)[:,-1]
 d=E.sum(axis=0)
 return dict(mode=mode,mass=np.sqrt(m[1]),A0=a[0],A1=b[0],U=u[0],omega0=w[0],omega1=w[1],N0=N[0],N1=N[1],bare=.5*m@N,C=r[-1]*u[-1],energy=B*r[-1]*u[-1],non=.5*(w*w)@N,r50=np.interp(.5,d/d[-1],r),r90=np.interp(.9,d/d[-1],r),frac24=np.interp(24,r,d/d[-1]),frac0=np.interp(24,r,E[0]/E[0,-1]),frac1=np.interp(24,r,E[1]/E[1,-1]))
if __name__=='__main__':
 w,v,*_=np.loadtxt('../../round1249/exact/params.txt');r,u,a,b=np.loadtxt('../../round1249/exact/profile.txt').T
 rows=[energy('original',r,a,b,u,np.array([w,v]))];grids=[]
 for mode in variants:
  sol=build(mode);w=freq(sol)
  a,b,u=evaluate(sol,r0)
  rows.append(energy(mode,r0,a,b,u,w))
  print(rows[-1],flush=True)
  np.savetxt(mode+'_profile.txt',np.c_[r0,u,a,b],fmt='%.17g')
  np.savetxt(mode+'_params.txt',[[*w,r0[-1]*u[-1]]],fmt='%.17g')
  fine=build(mode,56,4e-10)
  grids.append(dict(mode=mode,knots=len(sol.x),fine=len(fine.x),maxamp=abs(evaluate(sol,r0)-evaluate(fine,r0)).max(),maxw=abs(freq(fine)-w).max()))
 for name,data in [('profiles',rows),('grid',grids)]:
  with open(name+'.csv','w') as f:
   wr=csv.DictWriter(f,fieldnames=data[0]);wr.writeheader();wr.writerows(data)
