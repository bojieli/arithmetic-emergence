from equilibrium import *
from scipy.optimize import newton
from scipy.sparse.linalg import splu
from scipy.optimize import brentq
from pathlib import Path
mix=mixed
def solve_pole(job):
 label,mode,N,L=job
 d=np.load(f'{label}_{mode}_{N}_500.npz')
 r=d['r'][:L];w=float(d['w']);X=d['A'][:L]
 h=.5;d=n*(2*N+1);D=d*L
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
 pin=round(5/h)*d+2*n
 U=X.copy();U[:,0]-=1;U*=r[:,None,None]
 Fn=np.array([0]+[j for j in range(1,N+1) for _ in range(2)])[None,:,None]
 Wn=np.array([1]+[2]*(2*N))[None,:,None]*weights
 Gp=H+sp.csc_matrix(([1.],([pin],[pin])),shape=H.shape)
 dw=splu(Gp.tocsc(),permc_spec='NATURAL').solve((2*w*Fn**2*U).ravel()).real.reshape(X.shape)
 dq=h*np.sum(Wn*Fn**2*U*(U+2*w*dw))
 print('slope',label,mode,N,L,w,dq,flush=True)
 if mode=='solo' and label!='weak':
  for start in [.003,.01,.03]:
   try:
    z=newton(fun,complex(start),x1=start*1.05,tol=1e-10,maxiter=20)
    print('pole',label,mode,N,L,start,z,flush=True)
   except Exception as e:print('failed',e,flush=True)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(3) as pool:list(pool.map(solve_pole,[(f,m,N,L) for N,L in [(4,400),(5,500),(4,750)] for f in ['mixed','pure','weak'] for m in ['solo','uniform']]))
