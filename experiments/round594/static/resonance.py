from stationary import *
import scipy.sparse as sp
from scipy.sparse.linalg import splu
from scipy.optimize import newton
def run(job):
 pure,alt,N,L=job
 label=['mixed','pure'][pure]
 f=f'alt_{label}_1000_4.npz' if alt else glob.glob(f'../../round494/moving/rawm0.394*_{pure}.npz')[0]
 data=np.load(f)
 r,w=data['r'][:L],float(data['w']); X=data['A'][:L,:2*N+1]
 if X.shape[1]<2*N+1:X=np.pad(X,[(0,0),(0,2*N+1-X.shape[1]),(0,0)])
 h=r[1]-r[0];d=n*(2*N+1);D=d*L
 replace(alt)
 if N!=4 or L<500:
  import contextlib,io
  with contextlib.redirect_stdout(io.StringIO()):X=mix.solve(X,r,w,h,N)
 G=lap(r,w,h,N,X[-1,0].mean())
 A=kernel(X,True)[2].astype(complex)
 H=G+sp.bsr_matrix((A,np.arange(L),np.arange(L+1)),shape=G.shape)
 T=np.eye(2*N+1,dtype=complex)
 B=np.zeros((2*N+1,2*N+1))
 F=[]
 for j in range(N+1):
  if j:
   T[2*j-1:2*j+1,2*j-1:2*j+1]=np.array([[1,1j],[1,-1j]])/np.sqrt(2)
   B[2*j,2*j-1]=j*w;B[2*j-1,2*j]=-j*w
  W=np.sqrt(weights);val,V=np.linalg.eigh(W[:,None]*mix.M(j)/W)
  if j==0:val[0]=0
  for s in ([1,-1] if j else [1]):F.append((j*s*w,val*X[-1,0].mean()**2,V if s==1 else V.conj()))
 T=np.kron(T,np.eye(n))
 B=sp.kron(sp.eye(L),sp.kron(sp.csr_matrix(B),sp.eye(n)),format='csc')
 I=sp.eye(D,format='csc')
 u=np.zeros_like(X)
 u[:,1:3]=-1.5*X[:,1:3]-r[:,None,None]*np.gradient(X[:,1:3],h,axis=0)
 u*=r[:,None,None];u/=np.linalg.norm(u)
 v=(u*weights).ravel();u=u.ravel()
 def ghost(z):
  Z=np.zeros((d,d),complex)
  for i,(f,m,V) in enumerate(F):
   # time exp(z*t-i*f*t), outgoing exp(i*k*r), choose evanescent branch Im k>0
   a=f+1j*z
   p=(a*a-m)
   k=np.where(p.real>0,np.sign(a.real)*np.sqrt(p),1j*np.sqrt(-p))
   s=slice(n*i,n*(i+1))
   Z[s,s]=(V*np.exp(2j*np.arcsin(h*k/2)))@V.conj().T*W/W[:,None]
  return T.conj().T@Z@T
 init=ghost(0j);init[:n,:n]=np.eye(n)
 count=0
 def fun(z):
  nonlocal count
  count+=1
  y=sp.coo_matrix((init-ghost(z))/h**2)
  J=H+(z*z)*I-2*z*B+sp.coo_matrix((y.data,(y.row+D-d,y.col+D-d)),shape=H.shape)
  x=splu(J.tocsc(),permc_spec='NATURAL').solve(u)
  return 1/(v@x)
 z0=2j*np.pi/(732 if pure else 707)
 z=newton(fun,z0,x1=z0*.985,tol=2e-10,maxiter=20)
 print(label,alt,N,L,w,z,2*np.pi/z.imag,w/z.imag,count,flush=True)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(2) as pool:list(pool.map(run,[(p,a,N,L) for N,L in [(3,300),(4,500),(4,300)] for p in [0,1] for a in [0,1]]))
