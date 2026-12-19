from predict import *
from scipy.sparse.linalg import LinearOperator,eigs,splu
def calc(L,N):
 data=np.load(glob.glob('../../round494/moving/rawm0.407*.npz')[0])
 r,w=data['r'][:L],float(data['w']);X=data['A'][:L,:2*N+1]
 h=r[1]-r[0];d=n*(2*N+1);D=L*d
 U=X.copy();U[:,0]-=1;U*=r[:,None,None]
 G=lap(r,w,h,N,X[-1,0].mean())
 H=G+sp.bsr_matrix((kernel(X,True)[2],np.arange(L),np.arange(L+1)),shape=G.shape)
 F=np.array([0]+[j for j in range(1,N+1) for _ in range(2)])[None,:,None]
 b=-2*((G@U.ravel()).reshape(U.shape)+(w*F)**2*U)
 b0=b.copy();b0[:,1:]=0;b1=b-b0
 W=np.broadcast_to(np.array([1]+[2]*(2*N))[None,:,None]*weights,U.shape).copy().ravel()
 B=np.zeros((2*N+1,2*N+1))
 for j in range(1,N+1):
  B[2*j,2*j-1]=j*w;B[2*j-1,2*j]=-j*w
 B=sp.kron(sp.eye(L),sp.kron(sp.csr_matrix(B),sp.eye(n))).tocsc()
 I=sp.eye(D,format='csc')
 s=1e-5
 inv=splu((H+s*s*I-2*s*B).tocsc(),permc_spec='NATURAL')
 def inverse(v):
  a,p=v[:D],v[D:]
  u=inv.solve(2*(B@a)-s*a-p)
  return np.r_[u,a+s*u]
 A=LinearOperator((2*D,2*D),matvec=inverse,dtype=float)
 lam,Z=eigs(A,k=24,ncv=58,which='LM',tol=1e-8,v0=np.random.default_rng(571).standard_normal(2*D))
 vals=s+1/lam
 print(L,N,'freq,re,eigenperiod,amplitude neutral/charged')
 out=[]
 for j in np.argsort(abs(vals)):
  z=vals[j]
  if z.imag<1e-6 or z.imag>.00045:continue
  v=Z[:D,j];v=v/np.sqrt(np.sum(abs(v)**2*W))
  den=(W*v.conj())@(2*z*v-2*(B@v))
  c=v.reshape(U.shape)[0];u=U[0]
  phase=((c[2]*u[1]-c[1]*u[2])*weights).sum()/((u[1]**2+u[2]**2)*weights).sum()
  amp=[-2*phase*((W*v.conj())@q.ravel())/(w*den) for q in (b0,b1)]
  print('%.10g %.5g %.3f '%(z.imag,z.real,2*np.pi/z.imag),*amp,flush=True)
  out.append((z.imag,amp[0].real,amp[0].imag,amp[1].real,amp[1].imag))
 np.savetxt(f'coupled_{L}_{N}.txt',out)
 print('sum',np.sum(out,axis=0),flush=True)
if __name__=='__main__':
 for l,k in [(700,2),(800,3),(1000,4)]:calc(l,k)
