from run import *
from scipy.sparse.linalg import spsolve
for j,k,root in [(1,0,.36763384663423104),(0,1,.3551312218969047),(0,1,.30605430202258355),(1,0,.2992973117865904)]:
 for offset in [.0002,.00002,-.0002,-.00002]:
  w=root+offset
  b,c=blocks(w,j,False,k)
  K=mat(b); C=sp.kron(sp.eye(G.n),c);n=K.shape[0]
  e,Q=eigsh(K,k=1,sigma=0,tol=1e-12)
  q=Q[:,0];cq=C@q
  m=1+np.vdot(cq,spsolve(K,cq)).real
  A=sp.bmat([[None,sp.eye(n)],[-K,-C]],format='csc')
  L=eigs(A,sigma=0,k=2,tol=1e-11,return_eigenvectors=False)
  print(j,k,root,offset,abs(np.vdot(q,cq)),m,np.max(abs(-m*L**2/e[0]-1)),flush=True)
