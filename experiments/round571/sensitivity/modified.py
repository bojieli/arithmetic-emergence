from discrete import *
from scipy.sparse.linalg import LinearOperator,eigs,splu
def calc(dt):
 U,w,G,H,F,W,r=setup(dt)
 L=len(r);N=4;D=U.size
 b=-2*(G@U.ravel()).reshape(U.shape)
 b0=b.copy();b0[:,1:]=0;b1=b-b0
 q=F*np.sin(w*F*dt)/dt
 V,Y,Z=sp.linalg.spsolve(H,np.stack([b0.ravel(),b1.ravel(),(2*q*U).ravel()],axis=1),permc_spec='NATURAL').T.reshape((3,)+U.shape)
 dot=lambda v:2*np.sum(v*q*U*W)
 den=np.sum(F**2*np.cos(w*F*dt)*U**2*W)
 static=[-dot(A)/(den+dot(Z))/w for A in (V,Y)]
 W=W.ravel()
 B=np.zeros((2*N+1,2*N+1))
 for j in range(1,N+1):
  B[2*j,2*j-1]=np.sin(j*w*dt)/dt;B[2*j-1,2*j]=-B[2*j,2*j-1]
 B=sp.kron(sp.eye(L),sp.kron(sp.csr_matrix(B),sp.eye(n))).tocsc()
 I=sp.diags(np.broadcast_to(np.cos(F*w*dt),U.shape).ravel())
 s=1e-5
 inv=splu((H+s*s*I-2*s*B).tocsc(),permc_spec='NATURAL')
 def inverse(v):
  a,p=v[:D],v[D:]
  u=inv.solve(2*(B@a)-I@(s*a+p))
  return np.r_[u,a+s*u]
 A=LinearOperator((2*D,2*D),matvec=inverse,dtype=float)
 lam,Z=eigs(A,k=18,ncv=42,which='LM',tol=1e-8,v0=np.random.default_rng(571).standard_normal(2*D))
 vals=s+1/lam
 print(dt,'static',static,'freq,re,eigenperiod,amplitude neutral/charged')
 out=[[0,static[0],0,static[1],0]]
 for j in np.argsort(abs(vals)):
  z=vals[j]
  if z.imag<1e-6 or z.imag>.00045:continue
  v=Z[:D,j];v=v/np.sqrt(np.sum(abs(v)**2*W))
  den=(W*v.conj())@(2*z*(I@v)-2*(B@v))
  c=v.reshape(U.shape)[0];u=U[0]
  phase=((c[2]*u[1]-c[1]*u[2])*weights).sum()/((u[1]**2+u[2]**2)*weights).sum()
  amp=[-2*phase*((W*v.conj())@q.ravel())/(w*den) for q in (b0,b1)]
  print('%.10g %.5g %.3f '%(z.imag,z.real,2*np.pi/z.imag),*amp,flush=True)
  out.append((z.imag,amp[0].real,amp[0].imag,amp[1].real,amp[1].imag))
 np.savetxt(f'modified_{dt}.txt',out)
 print('sum',np.sum(out,axis=0),flush=True)
if __name__=='__main__':
 for dt in [.05,.025,.0125,.0001]:calc(dt)
