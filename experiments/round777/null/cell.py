import sys
sys.path.insert(0,'../../round769/distances')
from init import data,c
import numpy as np
from scipy.sparse.linalg import cg, LinearOperator
from scipy.fft import rfft,irfft
ids,b,chi=data('tour')
L,N=b.shape
M=(4*np.eye(N)-np.eye(N)[ids[:,1:]].sum(1))/8
assert np.array_equal(M,M.T) and np.linalg.matrix_rank(M)==124
def graph(x):
 return (4*x-sum(x[:,i] for i in ids[:,1:].T))/8
def grad(x):return np.roll(x,-1,axis=0)-x
def adj(x):return np.roll(x,1,axis=0)-x
def cell(h,rho=1,b=b):
 def apply(z):
    x=z.reshape(L,N)
    return (adj(b*grad(x))+(rho*h)**2*graph(x)).ravel()
 d=4*np.sin(np.pi*np.arange(1+L//2)/L)**2
 d[0]=np.inf
 def pre(z):
    x=z.reshape(L,N)
    return irfft(rfft(x,axis=0)/d[:,None],n=L,axis=0).ravel()
 op=lambda f:LinearOperator((L*N,L*N),dtype=float,matvec=f)
 r=-adj(b).ravel()
 x,err=cg(op(apply),r,M=op(pre),rtol=1e-12,maxiter=400)
 assert err==0
 x=x.reshape(L,N);x-=x.mean(axis=0)
 elastic=np.mean(b*(1+grad(x))**2)
 penalty=(h*rho)**2*np.mean(x*graph(x))
 k=elastic+penalty
 return np.sqrt(k),penalty/k,np.max(abs(apply(x)-r)),x
if __name__=='__main__':
 print('homogenized c, chiMchi/c²',c,np.mean(chi*graph(chi))/c**2)
 print('h period speed excessPct alpha FDalpha alphaOverH2 maxResidual')
 for h in [0,.002,.004,.008,.01,.02,.04,.08]:
    speed,alpha,res,x=cell(h)
    e=.001
    fd=(np.log(cell(h,1+e)[0])-np.log(cell(h,1-e)[0]))/(2*e)
    print(h,h*L,speed,100*(speed/c-1),alpha,fd,alpha/h**2 if h else '-',res)
 print('constant',cell(.04,b=b*0+c*c)[:3])
 print('same all species',cell(.04,b=np.repeat(b[:,:1],N,axis=1))[:3])
