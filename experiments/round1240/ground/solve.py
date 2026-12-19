import numpy as np
from scipy.integrate import solve_bvp,simpson,quad
from scipy.optimize import brentq
B=.95
s=np.roll(np.eye(5),1,axis=1)
mc,v=np.linalg.eigh((np.diag(4-2*np.cos(2*np.pi*np.arange(5)/5))-s-s.T)/8)
v=v[:,0]*np.sign(v[0,0])*np.sqrt(5)
m2=np.array([(1-np.cos(2*np.pi/5))/4,mc[0]])
mu=m2/m2[0]
def solve(L=36,tol=2e-9):
 def eq(x,y,p):
  u,w,g,a,b,h,j=y
  r=np.where(x>0,x,1.)
  return np.array([a,b,h,(1-g/r)*u,(p[0]-mu[1]*g/r)*w,-(u*u+mu[1]*w*w)/r,u*u-w*w])
 def bc(l,r,p):
  return np.array([l[0],l[1],l[2],l[6],r[0],r[1],r[5],r[6]])
 x=np.linspace(0,L,501)
 u=.8*x/np.cosh(.41*x)**2
 w=.6*x/np.cosh(.35*x)**2
 g=4*np.tanh(.525*x)
 init=np.array([u,w,g,np.gradient(u,x),np.gradient(w,x),np.gradient(g,x),x*0])
 sol=solve_bvp(eq,bc,x,init,p=[.63],tol=tol,max_nodes=30000)
 assert sol.success,sol.message
 return sol
def dim(sol,target=.85):
 def mass(x):
  a,b=sol.sol(x)[:2]
  return a*a+mu[1]*b*b
 total=sol.y[2,-1]
 x24=brentq(lambda x:quad(mass,0,x,epsabs=1e-11)[0]-target*total,.1,20)
 L=24/x24
 eps=B/(L*L*m2[0])
 w=np.sqrt(m2-B/L**2*np.array([1.,sol.p[0]]))
 return L,eps,w
def profile(sol,r,target=.85):
 L,eps,w=dim(sol,target)
 x=r/L;z=sol.sol(np.minimum(x,sol.x[-1]))
 y=z[:3]/np.where(x>0,x,1.)
 y[:,x==0]=z[3:6,x==0]
 y[:2,x>=sol.x[-1]]=0
 return y*np.array([eps,eps,eps/2])[:,None]
if __name__=='__main__':
 sol=solve()
 L,eps,w=dim(sol)
 print('m',np.sqrt(m2),'mu',mu,'lambda',sol.p,'dimensionless tail',sol.y[2,-1])
 print('L,eps,omega',L,eps,w)
 print('A0,A1,U',profile(sol,np.array([0.])).ravel())
 r=np.arange(8193)/8
 a,b,u=profile(sol,r)
 np.savetxt('profile.txt',np.array([r,u,a,b]).T,fmt='%.17g')
 np.savetxt('params.txt',[[*w,r[-1]*u[-1],L,eps]],fmt='%.17g')
