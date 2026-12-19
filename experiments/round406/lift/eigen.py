exec(open('mesh.py').read().split('def solve_mesh')[0])
from scipy.sparse import bmat
from scipy.sparse.linalg import eigsh,eigs
for label in ['1.2','1.5','1.6','1.7','1.8']:
 for h in [1.,.5]:
  d=np.load('sol'+label+'.npz');w=float(d['w'])
  ix=np.arange(round(h*20),round(90/h)*round(h*20),round(h*20))
  r=d['r'][ix];n=len(r)
  X=d['Y'][x][:,ix].T+np.sqrt(2)*np.cos(4*np.pi*z/5)*d['u'][x][:,ix].T
  H=hess(X,1,w)
  A=diags([-1.,2.,-1.],[-1,0,1],shape=(n,n))/h**2
  K=(kron(A,eye(25))+bd(H)).tocsc()
  J=np.kron(np.eye(5),(np.sin(2*np.pi*np.subtract.outer(np.arange(5),np.arange(5))/5)+2*np.sin(4*np.pi*np.subtract.outer(np.arange(5),np.arange(5))/5))/5)
  assert np.allclose(J@J,-Q)
  e,v=eigsh(K,k=2,sigma=-.05,tol=1e-10)
  G=bmat([[None,eye(25*n)],[-K,-2*w*kron(eye(n),J)]],format='csc')
  l,b=eigs(G,sigma=0,k=4,tol=1e-9)
  print(label,h,e[0],e[1],max(l.real),l[abs(l).argmin()],max(np.linalg.norm(G@b-b*l,axis=0)),flush=True)
