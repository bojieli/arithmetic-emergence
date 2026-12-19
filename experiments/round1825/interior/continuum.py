import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import solve_bvp
B=.95/4
m=np.array([.4156269377774534,.3594356706798569])
A=4*B/m[1]**2
spectrum=np.loadtxt('spectrum.txt')
assert abs(spectrum[24]-spectrum[25])+abs(spectrum[34]-spectrum[35])<1e-12
m=np.sqrt(spectrum[[24,34]])
def solve(scale):
 h=.125
 r=np.arange(0,128+h/2,h)
 slope=np.array([.1067771285395956,.090300170832634433])/(scale**2*np.sqrt(2))
 z=[];freq=[]
 for mass,d in zip(m,slope):
  lam,v=eigh_tridiagonal(2*B/h**2+mass**2*r[1:-1]**2/(A+r[1:-1]**2),np.full(len(r)-3,-B/h**2),select='i',select_range=(0,0))
  freq.append(lam[0])
  z.append(np.r_[0,v[:,0]*h*d/v[0,0],0])
 def ode(r,q,l):
  y,p=q[:2];z=q[2:4];v=q[4:]
  R=m**2@(z*z)/B;F=y*y/(A+y*y);H=1+R*F
  Hy=2*y*A*R/(A+y*y)**2
  return np.vstack((p,-(.5*Hy*p**2+2*F*p*(m**2@(z*v))/B)/H,v,z*(m[:,None]**2*F*p**2-l[:,None])/B))
 def bc(a,b,l):return np.r_[a[0],b[1]-1,a[2:4],b[2:4],a[4:]-slope]
 sol=solve_bvp(ode,bc,r,np.vstack((r,r*0+1,z,np.gradient(z,h,axis=1))),p=freq,tol=1e-10,max_nodes=30000)
 assert sol.success,sol.message
 q=sol.sol(r);y,p=q[:2];z=q[2:4];v=q[4:]
 H=1+(m**2@(z*z)/B)*y*y/(A+y*y)
 stress=H*p*p+np.sum(v*v,axis=0)+sol.p@(z*z)/B
 print(scale,np.sqrt(sol.p),y[-1]-r[-1],np.max(abs(stress-1)),np.min(z),np.max(abs(v[:,-1])))
 assert np.min(z)>-1e-10 and np.max(abs(stress-1))<1e-8 and np.all(sol.p<m*m)
 np.savetxt(f'profile-{scale}.txt',np.column_stack([y,z.T,np.broadcast_to(np.sqrt(sol.p),(len(r),2))]),fmt='%.17g')
solve(1.5)
