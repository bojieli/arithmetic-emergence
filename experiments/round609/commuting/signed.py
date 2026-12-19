from equilibrium import *
from scipy.optimize import newton
from scipy.sparse.linalg import splu
def search(job):
 label,mode,p,q,N,L=job
 z=np.load(f'swap_{label}_1_5.npz' if mode else f'{label}_uniform_5_500.npz')
 w=float(z['w']);r=z['r'][:L];h=r[1]-r[0]
 A={j:v[:,0] for j,v in mixed.unpack(z['A'][:L,:2*N+1]).items()}
 def mass(j,p=0,q=0):
  c=2*j%5
  if c==0:return (2-np.cos(2*np.pi*p/5)-np.cos(2*np.pi*q/5))/4
  b=h1 if c in [1,4] else h2
  i=p*pow(int(c),-1,5)%5
  if mode and c in [1,4] and i in [0,1]:i=1-i
  return sorted(b)[i]
 jj=np.arange(-N,N+1);M=np.array([mass(j,p,q) for j in jj]);d=len(jj)
 H=np.zeros((L,d,d),complex)
 for i in jj:
  for j in jj:
   H[:,i+N,j+N]=sum(A[t]*A[i-j-t]*(mass(i-j)*.5+mass(j+t,p,q)) for t in A if i-j-t in A)
 T=sp.diags([-1.,2.,-1.],[-1,0,1],shape=(L,L),format='csr')/h**2
 T[0,0]+=1/h**2
 G=sp.kron(T,sp.eye(d))+sp.bsr_matrix((H,np.arange(L),np.arange(L+1)),shape=(L*d,L*d))
 def fun(z):
  f=w*jj+1j*z
  a=f*f-M*A[0][-1]**2
  k=np.where(a.real>0,np.sign(f.real)*np.sqrt(a),1j*np.sqrt(-a))
  diag=np.tile(-f*f,L)
  diag[-d:]-=np.exp(2j*np.arcsin(h*k/2))/h**2
  x=splu((G+sp.diags(diag)).tocsc(),permc_spec='NATURAL').solve(u)
  return 1/(u.conj()@x)
 roots=[]
 for b in ([1,2,3,-1,-2,-3] if p else [1,3,2]):
  u=np.zeros((L,d),complex);u[:,b+N]=r*A[1];u=u.ravel()
  starts=[w*b+s*np.sqrt(mass(b,p,q))*(1-v) for v in [.046,.014] for s in [1,-1]]
  if p==0 and b==1:starts=[2*w-.0016,1e-7j,2e-7]+starts
  for start in starts:
   s=1j*start+(.000006 if abs(start)>.0001 else 1e-8)
   try:
    z=newton(fun,s,x1=s+1e-7,tol=1e-11,maxiter=20)
    if abs(fun(z))>1e-7:continue
    if min([abs(z-m) for m in roots]+[100])<1e-8:continue
    roots.append(z)
    print(label,mode,p,q,N,L,b,start,'pole',z.real,z.imag,flush=True)
   except Exception:pass
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(3) as pool:list(pool.map(search,[('mixed',1,p,q,5,500) for p in [0,1,2] for q in [0,1,2]]))
