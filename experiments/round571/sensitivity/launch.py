from predict import *
def setup(dt,c0,cc,h=.5,R=500):
 data=np.load(glob.glob('../../round494/moving/rawm0.407*.npz')[0])
 r,w=data['r'][:round(R/h)],float(data['w']);X=data['A'][:len(r),:9]
 L=len(r);N=4;d=n*(2*N+1);D=L*d
 U=X.copy();U[:,0]-=1;U*=r[:,None,None]
 F=np.array([0]+[j for j in range(1,N+1) for _ in range(2)])[None,:,None]
 W=np.broadcast_to(np.array([1]+[2]*(2*N))[None,:,None]*weights,U.shape).copy()
 init=U.copy();w0=w
 Q=w*np.sum(F**2*W*U**2)*h
 G=lap(r,w,h,N,X[-1,0].mean())+sp.diags(np.broadcast_to((w*F)**2,U.shape).ravel())
 T=sp.diags([-1.,2.,-1.],[-1,0,1],shape=(L,L),format='csr')/h**2
 T[0,0]+=1/h**2;T[-1,-1]-=1/h**2
 G=G+sp.kron(T@T,sp.eye(d,format='csc'),format='csc')*h**2/12
 G=sp.diags(np.broadcast_to(np.where(F==0,c0*c0,cc*cc),U.shape).ravel())@G
 pin=round(5/h)*d+2*n
 Jg=sp.csc_matrix(([1.],([pin],[pin])),shape=G.shape)
 def lift(Y):return np.broadcast_to(Y,U.shape).ravel()
 for it in range(15):
  wx=2*np.sin(w*F*dt/2)/dt
  q=F*np.sin(w*F*dt)/dt
  B=G+Jg-sp.diags(lift(wx**2))
  X=U/r[:,None,None];X[:,0]+=1
  f,ff,H=kernel(X,True)
  residual=B@U.ravel()+(r[:,None,None]*f).ravel()
  den=np.sum(q*U**2*W)*h
  print('it',it,w,np.abs(residual).max(),den-Q,flush=True)
  A=sp.bsr_matrix((H,np.arange(L),np.arange(L+1)),shape=G.shape)
  if np.abs(residual).max()<1e-10 and abs(den-Q)<1e-9:break
  rhs=np.stack([-residual,(2*q*U).ravel()],axis=1)
  V,Y=sp.linalg.spsolve((B+A).tocsc(),rhs,permc_spec='NATURAL').T.reshape((2,)+U.shape)
  d=np.sum(F**2*np.cos(w*F*dt)*U**2*W)*h
  dot=lambda v:2*np.sum(v*q*U*W)*h
  dw=(Q-den-dot(V))/(d+dot(Y))
  U=U+V+dw*Y;w+=dw
 else:raise ValueError('stationary solve failed')
 return U,w,G,(B+A-Jg).tocsc(),F,W,r,init,w0

from scipy.sparse.linalg import LinearOperator,eigs,splu
def calc(dt,eps,mode):
 U,w,G,H,F,W,r,U0,w0=setup(dt,1+eps*(mode==0),1+eps*(mode==1))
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
 Zeq=Z
 lam,Z=eigs(A,k=18,ncv=42,which='LM',tol=1e-8,v0=np.random.default_rng(571).standard_normal(2*D))
 vals=s+1/lam
 print(dt,'static',static,'freq,re,eigenperiod,amplitude neutral/charged')
 du=(U0-U).ravel()
 Bt=np.zeros((2*N+1,2*N+1))
 for j in range(1,N+1):
  Bt[2*j,2*j-1]=j;Bt[2*j-1,2*j]=-j
 Bt=sp.kron(sp.eye(L),sp.kron(sp.csr_matrix(Bt),sp.eye(n))).tocsc()
 ip0=(B-w0*Bt)@U0.ravel()
 dQ=2*np.sum(W*q.repeat(n,axis=2).repeat(L,axis=0).ravel()*U.ravel()*du)-np.sum(W*(Bt@U.ravel())*ip0)
 dW=dQ/(den+2*np.sum(W*q.repeat(n,axis=2).repeat(L,axis=0).ravel()*U.ravel()*Zeq.ravel()))
 out=[[0,w/w0,dW/w0]]
 for j in np.argsort(abs(vals)):
  z=vals[j]
  if z.imag<1e-6 or z.imag>.00045:continue
  v=Z[:D,j];v=v/np.sqrt(np.sum(abs(v)**2*W))
  den=(W*v.conj())@(2*z*(I@v)-2*(B@v))
  c=v.reshape(U.shape)[0];u=U[0]
  phase=((c[2]*u[1]-c[1]*u[2])*weights).sum()/((u[1]**2+u[2]**2)*weights).sum()
  amp=[-2*phase*z*((W*v.conj())@(ip0+z*(I@du)-2*(B@du)))/(w0*den)]
  print('%.10g %.5g %.3f '%(z.imag,z.real,2*np.pi/z.imag),*amp,flush=True)
  out.append((z.imag,amp[0].real,amp[0].imag))
 np.savetxt(f'launch_{dt}_{mode}_{eps}.txt',out)
 print('sum',np.sum(out,axis=0),flush=True)

if __name__=='__main__':
 for dt,mode in ((.05,0),(.025,0),(.05,1)):
  for sign in [-1,1]:
   calc(dt,sign*1e-6,mode)
