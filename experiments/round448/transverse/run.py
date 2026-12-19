from transverse import *
from scipy.optimize import brentq
from scipy.sparse.linalg import eigs,eigsh
R,h=map(float,sys.argv[1:3])
G=Grid(3,R,h)
Y,u=guess(G,53.8,11)
cur=newton(G,np.clip(Y,.05,None),u,J=53.8,maxit=400)
def at(w):
 global cur
 while abs(w-cur['w'])>1e-12:
  om=cur['w']+np.clip(w-cur['w'],-.002,.002)
  nxt=newton(G,cur['Y'],cur['u'],w=om,maxit=40)
  assert nxt and np.max(abs(nxt['u']-cur['u']))<.3*np.max(abs(cur['u']))
  cur=nxt
 return cur['Y'][:,xx]+np.sqrt(2)*np.cos(4*np.pi*zz/5)[None]*cur['u'][:,xx]
S=sp.diags(G.w**(-.5)); D=(S@G.Ku@S).tocsr()
td,P=la.eigh(T25)
def blocks(w,j=1,odd=False,k=0,ell=0):
 X=at(w)
 H=hessj(X,j,w)
 if k:
  A=X[:,:,None]**2*I25
  H+=.5*(A+T25@A@T25)*(2-2*np.cos(2*np.pi*k/5))/8
 p=P[:,(td<0)==odd]
 b=p.T@H@p
 m=p.shape[1]; Id=np.eye(m)
 b+=((D.diagonal()+ell*(ell+1)/G.r**2)[:,None,None]*Id)
 return b,2*w*p.T@J25@p
def inertia(b):
 z=b[0];neg=0
 for i,off in enumerate(D.diagonal(1)):
  z=(z+z.conj().T)/2
  neg+=np.sum(np.linalg.eigvalsh(z)<0)
  z=b[i+1]-off**2*np.linalg.inv(z)
 return neg+np.sum(np.linalg.eigvalsh(z)<0)
def mat(b):
 off=D-sp.diags(D.diagonal())
 return (sp.kron(off,sp.eye(b.shape[1]))+blockdiag(b)).tocsc()
def lowest(w):
 K=mat(blocks(w)[0])
 e=eigsh(K,k=1,sigma=-.025,return_eigenvectors=False,tol=1e-11)[0]
 return e
def test(w):
 b,c=blocks(w)
 K=mat(b);C=sp.kron(sp.eye(G.n),c);n=K.shape[0]
 A=sp.bmat([[None,sp.eye(n)],[-K,-C]],format='csc')
 L,V=eigs(A,sigma=0,k=4,tol=1e-11)
 print('mode',w,summary(G,cur)['J'],lowest(w),inertia(b),flush=True)
 for i in np.argsort(abs(L))[:2]:
  q,v=np.split(V[:,i],2);t=np.vdot(v,v).real;u=np.vdot(q,K@q).real
  print('lam',L[i],'energyRatio',(t+u)/(t+abs(u)),'res',la.norm(A@V[:,i]-L[i]*V[:,i]),flush=True)
def control(w):
 for j in range(3):
  for odd in (False,True):
   for k in (0,1):
    if not (j or k or odd):continue
    b,c=blocks(w,j,odd,k)
    print('inertia',w,j,odd,k,inertia(b),inertia(blocks(w,j,odd,k,1)[0]),flush=True)
np.random.seed(448)
if __name__!="__main__": bounds=[]
else: bounds=[(.365,.375),(.295,.301)]
for lo,hi in bounds:
 root=brentq(lowest,lo,hi,xtol=2e-10)
 at(root)
 print('root',R,h,root,summary(G,cur)['J'],flush=True)
 for x in (root+.0002,root-.0002):
  test(x)
if __name__=="__main__" and h==.5 and R==90:
 for w in (.30,.298,.34,.368):control(w)
