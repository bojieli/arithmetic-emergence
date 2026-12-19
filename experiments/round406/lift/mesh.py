exec(open("constrain.py").read().rsplit('for label in',1)[0])
from scipy.sparse import diags,kron,eye,bsr_matrix
from scipy.sparse.linalg import spsolve
def bd(B):
 return bsr_matrix((B,np.arange(len(B)),np.arange(len(B)+1)),shape=(B.shape[0]*B.shape[1],)*2)
# Newton solve a radial discretization with fixed far boundary sampled from the continuum solution
def solve_mesh(label,h):
 d=np.load('sol'+label+'.npz')
 ix=np.arange(int(round(h*20)),len(d['r'])-1,int(round(h*20)))
 r=d['r'][ix];w=float(d['w'])
 X=d['Y'][x][:,ix].T+np.sqrt(2)*np.cos(4*np.pi*z/5)*d['u'][x][:,ix].T
 J=np.kron(np.eye(5),np.sin(4*np.pi*np.subtract.outer(np.arange(5),np.arange(5))/5)*.4)
 # even sector (neutral and cos2 per x)
 U=np.kron(np.eye(5),np.stack([np.ones(5)/np.sqrt(5),np.sqrt(.4)*np.cos(4*np.pi*np.arange(5)/5)],axis=1))
 n=len(r);A=diags([-1.,2.,-1.],[-1,0,1],shape=(n,n))/h**2
 Y=(X-1)*r[:,None]
 C=np.zeros_like(Y);C[-1]=300*(d['Y'][x,-1]-1)/h**2
 for _ in range(5):
  X=1+Y/r[:,None]
  g=.5*X*((X**2)@L)
  F=A@Y-C+r[:,None]*(.5*(g+g@T)-w*w*(X@Q))
  H=hess(X,0,w).real
  if abs(F).max()<5e-12:break
  K=kron(A,eye(10))+bd(U.T@H@U)
  Y-=spsolve(K.tocsr(),(F@U).ravel()).reshape(n,10)@U.T
 residual=abs(F).max()
 assert residual<5e-11
 phase=Y@J
 phase_err=np.linalg.norm(A@phase+np.einsum('ijk,ik->ij',H,phase))/np.linalg.norm(phase)
 u=Y@Q; u*=2*w/np.sqrt(np.sum(u*Y))
 print(label,h,residual,phase_err, 'rad',*[count(H,h,e,u) for e in [-1e-9,1e-9,1e-5]],'transverse',*[count(hess(X,j,w),h,1.e-7) for j in [1,2]],'ell1',*[count(H+(2/r**2)[:,None,None]*I,h,e) for e in [-1.e-5,0,1.e-5]],flush=True)
for label in ['1.0','1.2']:
 for h in [.5,.25,.1]:solve_mesh(label,h)
