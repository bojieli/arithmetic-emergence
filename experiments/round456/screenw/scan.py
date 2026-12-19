from screen import *
from cell import *
from scipy.sparse.linalg import eigsh,eigs
from scipy.optimize import brentq
np.random.seed(456)
mode=sys.argv[1]
f,R,h=map(float,sys.argv[2:])
G=b.Grid(3,R,h);mu=f*MU
configure(G,mu,mode)
p=np.load(f'{mode}-{f}-{R}-{h}.npz')
t=dict(p)
def at(w):
 global t
 while abs(w-t['w'])>1e-11 or 'res' not in t:
  om=float(t['w'])+np.clip(w-t['w'],-.0025,.0025)
  new=b.newton(G,t['Y'],t['u'],w=om)
  assert new and np.max(abs(t['u']-new['u'])) < .15
  t=new
 return t
S=sp.diags(G.w**(-.5));D=S@G.Ku@S
d,P=la.eigh(T25)
def blocks(w,j,k,odd):
 p=P[:,(d<0)==odd]
 t=at(w)
 X=t['Y'][:,xx]+np.sqrt(2)*np.cos(4*np.pi*zz/5)[None]*t['u'][:,xx]
 s=np.mean(X**2,axis=1)
 g=mu**2*(s*np.log(s)/2 if mode=='cw' else 1-s**(-.5))
 H=hessj(X,j,w)+I25*g[:,None,None]
 if k:
  A=X[:,:,None]**2*I25
  H+=.5*(A+T25@A@T25)*(2-2*np.cos(2*np.pi*k/5))/8
 assert j or k or odd
 H=p.T@H@p
 H+=D.diagonal()[:,None,None]*np.eye(p.shape[1])
 return H,2*w*p.T@J25@p
def inertia(H,shift=0):
 z=H[0];neg=0
 for i,off in enumerate(D.diagonal(1)):
  z=(z+z.conj().T)/2-shift*np.eye(z.shape[0])
  neg+=np.sum(np.linalg.eigvalsh(z)<0)
  z=H[i+1]-off**2*np.linalg.inv(z)
 return neg+np.sum(np.linalg.eigvalsh(z)<shift)
def mat(H):
 return (sp.kron(D-sp.diags(D.diagonal()),sp.eye(H.shape[1]))+blockdiag(H)).tocsc()
def low(w,j=0,k=1):
 H,c=blocks(w,j,k,False)
 return eigsh(mat(H),sigma=-.03,k=1,tol=1e-10,return_eigenvectors=False)[0]
def check(w):
 t=at(w)
 print('candidate',fmt(summary(G,t)),flush=True)
 for j in range(3):
  for k in range(2):
   for odd in (False,True):
    if not (j or k or odd):continue
    H,c=blocks(w,j,k,odd)
    print('transverse',j,k,int(odd),inertia(H,1e-7),flush=True)
 Y,u=t['Y'],t['u']
 s=np.mean(Y**2+u**2,axis=1)
 g=mu**2*(s*np.log(s)/2 if mode=='cw' else 1-s**(-.5))
 # imaginary homogeneous phase sector
 B=hess_v(Y,u)+(g+D.diagonal()-w*w)[:,None,None]*np.eye(5)
 q=(np.sqrt(G.w[:,None])*u).ravel()
 print('phase',inertia(B,-1e-8),inertia(B,1e-8),np.linalg.norm(mat(B)@q)/np.linalg.norm(q))
 print('static,fixedJ',screenindex(G,t))
 # real homogeneous block ℓ=1, then ℓ=2
 YU=b.hess(Y,u)
 YU[:,x5+5,x5+5]-=w*w
 YU+=D.diagonal()[:,None,None]*np.eye(10)
 YU[-1,x5,x5]+=(G.KY[-1,-1]-G.Ku[-1,-1])/G.w[-1]
 q=np.sqrt(G.w[:,None])*np.gradient(np.hstack((Y,u)),h,axis=0)
 q=q.ravel()/np.linalg.norm(q)
 for ell in [1,2]:
  H=YU+np.eye(10)*(ell*(ell+1)/G.r**2)[:,None,None]
  a,v=eigsh(mat(H),sigma=0,k=2)
  i=np.argmin(abs(a))
  print('angular',ell,'index at 1e-7',inertia(H,1e-7),'eigs',a,'translation overlap',abs(v[:,i]@q),flush=True)
from screen import inertia as screenindex
start=float(p['w'])
prev=start;v0=low(start)
print('start',start,v0)
for w in np.linspace(.385,.295,19):
 v=low(w)
 print('scan',w,t['J'],v,flush=True)
 if v*v0<0:
  a=brentq(low,w,prev,xtol=1e-9)
  print('wroot',a,at(a)['J'],flush=True)
 if v<0 and h==.25 and R==200:
  H,c=blocks(w,0,1,False);K=mat(H)
  A=sp.bmat([[None,sp.eye(K.shape[0])],[-K,-sp.kron(sp.eye(G.n),c)]],format='csc')
  l,q=eigs(A,sigma=.04,k=4,tol=1e-10)
  i=l.real.argmax()
  print('growth',w,l[i],la.norm(A@q[:,i]-l[i]*q[:,i]),flush=True)
 prev=w;v0=v
for w in [.30,.33]:check(w)
