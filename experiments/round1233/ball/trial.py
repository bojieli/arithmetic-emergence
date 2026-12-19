from scipy.special import spherical_jn,roots_legendre
from scipy.linalg import eigh
import numpy as np,sys
sys.path.insert(0,'../../round1230/bound')
from full import *
def solve(m,T,K,nk,nr,d,nt=2,save=False):
 k,a=roots_legendre(nk);k=(1+k)*K/2;a*=K/2
 x,h=roots_legendre(nr);x=(x+1)*R/2;h*=R/2
 y=np.sqrt(2/np.pi)*np.outer(x*np.sqrt(h),k*np.sqrt(a))
 V=y*spherical_jn(0,np.outer(x,k))
 G=-c*k*y*spherical_jn(1,np.outer(x,k))
 w=np.hypot(m,c*k)
 M=np.vstack([w*V,m*V,G])/w/np.sqrt(2)
 P=M.T@M
 W=np.zeros((d*nk,d*nk))
 for i in range(d):
  for j in range(d):
   Q=P if i==j else P-V.T@V
   b=np.subtract.outer((-1)**i*w,(-1)**j*w)
   F=np.mean([np.cos(t*b) for t in np.linspace(-T/2,T/2,nt)],axis=0)
   W[i*nk:(i+1)*nk,j*nk:(j+1)*nk]=F*Q
 e,Z=eigh(W,subset_by_index=[d*nk-1]*2)
 q=Z[:,0]
 if save:np.savez(f'coeff_{m}_{T}_{d}.npz',q=q,k=k,a=a,w=w,M=M)
 return e[0]
if __name__=='__main__':
 for m in [m1,mc]:
  for T in [256,512,1024]:
   for K in [.125,.333,1.,2.]:
    print(m,T,K,[solve(m,T,K,80+int(T*K/2),int(28+24*K),d) for d in (1,2)],flush=True)
