import numpy as np
from scipy.linalg import solve
from scipy.linalg import null_space
rng=np.random.default_rng(1104)
def mat(n,mode):
 if mode=='signed':
  X=rng.normal(size=(n,n))
  X-=X.mean(axis=1,keepdims=True)
  M=X.T@X
 elif mode=='positive':
  A=rng.random((n,n))
  A+=A.T.copy()
  M=np.diag(A.sum(0))-A
 else:
  I=np.eye(n)
  B=I.reshape(3,5,n)
  M=sum((B-np.roll(B,1,axis=i)).reshape(n,n) for i in (0,1))
  M=M+M.T
 return M/np.linalg.eigvalsh(M)[-1]
def cell(M,b,frac):
 l,n=b.shape
 Q=np.kron(null_space(np.ones((1,l))),np.eye(n))
 D=np.kron(np.eye(l)-np.roll(np.eye(l),1,axis=0),np.eye(n))
 J=np.kron(np.ones((l,1)),np.eye(n))
 H=(D@Q).T@(b.ravel()[:,None]*(D@Q))
 I=np.eye(H.shape[0])
 m,V=np.linalg.eigh(M)
 t=np.linalg.eigvalsh(H)[0]*frac
 F=(D@Q).T@(b.ravel()[:,None]*J)
 G=J.T@(b.ravel()[:,None]*J)
 B=Q.T@np.kron(np.eye(l),M)@Q
 S=[];trial=[];actual=[]
 z=-Q@solve(H,F@np.ones(n),assume_a='pos')
 v0=np.ones(n)/np.sqrt(n)
 T=H+t*B
 u0=-solve(T,F@v0,assume_a='pos')
 K=(v0@G@v0+v0@F.T@u0)/l
 alpha=t*u0@B@u0/(l*K)
 A=(1/np.mean(1/b,axis=0)).mean()
 for val in np.unique(np.round(m,11)):
  P=V[:,np.abs(m-val)<1e-10]
  f=F@P
  Y=Q.T@(z[:,None]*(J@P))
  L=T-t*float(m[np.argmin(abs(m-val))])*I
  C=(P.T@G@P-f.T@solve(L,f,assume_a='pos'))/l
  out=(P.T@G@P+Y.T@f+f.T@Y+Y.T@L@Y)/l
  assert np.linalg.eigvalsh(out-C)[0]>-1e-10
  trial.extend(np.diag(out))
  actual.extend(np.linalg.eigvalsh(C))
 assert len(actual)==n and abs(actual[0]-K)<1e-11 and abs(np.mean(trial)-A)<1e-11
 assert np.mean(actual)<=A+1e-11 and A<=K*(1-alpha)+1e-11
 assert min(actual)>0 and min(actual[1:])<=K-(K-A)*n/(n-1)+1.e-10
 return np.mean(actual),A,K,alpha,1-np.sqrt(min(actual[1:])/K)
for name,n in [('positive',7),('signed',9),('torus',15)]:
 M=mat(n,name)
 if name=='signed':assert np.max(M-np.diag(np.diag(M)))>0
 for mode in ('shared','variable'):
  b=rng.uniform(.5,2,(6,n))
  if mode=='shared':b[:]=b[:,:1]
  for frac in [.01,.5,.97]:
   row=cell(M,b,frac)
   print(name,mode,frac,*['%.10g'%v for v in row])
