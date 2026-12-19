from dirac import *
from scipy.optimize import minimize
def solve(m,T,N,n):
 A=matrix(m,T,N,n)
 def fn(w):
  s=np.sqrt(np.repeat(w,2*n))
  B=s[:,None]*A*s[None,:]
  e,Z=eigh(B,subset_by_index=[len(A)-1]*2)
  return e[0],e[0]*np.sum(Z.reshape(N,-1)**2,axis=1)/w
 r=minimize(fn,np.ones(N)/N,jac=True,method='SLSQP',bounds=[(1e-8,1)]*N,constraints=dict(type='eq',fun=lambda x:sum(x)-1),tol=1e-11)
 return r.fun,r.x
for m in (m1,mc):
 for n in (5,6,7,10,13):
  print(m,n,solve(m,2000,n,10))
