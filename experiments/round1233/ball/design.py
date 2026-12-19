from trial import *
from scipy.optimize import minimize
def design(m,T,K,nk,nr,d,nt=13,save=False):
 k,a=roots_legendre(nk);k=(1+k)*K/2;a*=K/2
 x,h=roots_legendre(nr);x=(x+1)*R/2;h*=R/2
 y=np.sqrt(2/np.pi)*np.outer(x*np.sqrt(h),k*np.sqrt(a))
 V=y*spherical_jn(0,np.outer(x,k))
 G=-c*k*y*spherical_jn(1,np.outer(x,k))
 w=np.hypot(m,c*k)
 M=np.vstack([w*V,m*V,G])/w/np.sqrt(2)
 if d==2:
  M=np.hstack([M,np.vstack([-M[:nr],M[nr:]])])
  w=np.r_[w,-w]
 P=M.T@M;b=np.subtract.outer(w,w)
 times=np.linspace(0,T/2,nt)
 X=P*np.cos(times[:,None,None]*b)
 def fn(p,full=False):
  A=np.tensordot(p,X,axes=1)
  e,Z=eigh(A,subset_by_index=[len(A)-1]*2)
  q=Z[:,0]
  if full:return q
  return e[0],(X@q)@q
 r=minimize(fn,np.ones(nt)/nt,jac=True,method='SLSQP',bounds=[(0,1)]*nt,constraints=dict(type='eq',fun=lambda z:sum(z)-1),tol=1e-10)
 q=fn(r.x,True)
 t=np.linspace(0,T/2,257)
 l=np.sum(abs(M@(q[:,None]*np.exp(-1j*np.outer(w,t))))**2,axis=0)
 if save:np.savez(f'wit{m}_{T}_{d}.npz',q=q,k=k,a=a,w=w,M=M,wt=r.x,times=times)
 print(m,d,K,T,r.fun,l.min(),t[np.argmin(l)],l[0],l[-1],[(round(float(ti),1),round(float(bi),4)) for ti,bi in zip(times,r.x) if bi>1e-4],flush=True)
if __name__=='__main__':
 for m in (m1,mc):
  for K in (.2,.3,.5,1):
   for d in (1,2):
    design(m,256,K,48,26,d,17)
