import numpy as np,sys
from scipy.optimize import minimize
sys.path.insert(0,'../../round600/abelian')
from bands import graph,kernels
V,hops=graph(1)
K=kernels((6*np.eye(125)-np.eye(125)[hops].sum(0))/8)[1][1]/10
target=np.sort(K)
print(np.unique(K.round(7),return_counts=True))
z=np.exp(2j*np.pi/5)
x,y,t,_=V.T
u=np.arange(5)
def rho(j):
 R=np.eye(5,dtype=complex)[(u[None,:]-x[:,None])%5]
 return R*z**(t[:,None,None]+y[:,None,None]*u[None,None,:])*np.exp(2j*np.pi*j*x[:,None,None]/25)
def cost(v,R,l):
 w=v[:5]+1j*v[5:]
 f=np.linalg.norm(w)
 w=w/f
 p=np.einsum('abc,c->ab',R,w)
 q=(p@w.conj()).real
 r=np.argsort(q);d=q[r]-target
 m=np.max(np.abs(d))
 b=d/m
 y=b**(l-1)
 a=np.sum(y*b)**(1/l)
 g=np.empty_like(y);g[r]=y*a**(1-l)
 h=g@(p+np.einsum('acb,c->ab',R.conj(),w)-2*q[:,None]*w)/f
 return m*a,np.r_[h.real,h.imag]
if __name__=='__main__':
 rng=np.random.default_rng(627)
 best=1
 for i in range(300):
  j=1+(i%2)
  R=rho(j)
  v=rng.normal(size=10)
  for l in (2,4,10,32,100):
   result=minimize(cost,v,args=(R,l),jac=True,method='L-BFGS-B',options={'maxiter':120,'ftol':1e-13})
   v=result.x
  if result.fun<best:
   best=result.fun
   print(i,j,best,v)
   np.savez('winner.npz',j=j,v=v)
