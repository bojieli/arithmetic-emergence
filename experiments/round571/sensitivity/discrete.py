from predict import *
def setup(dt,h=.5,R=500):
 data=np.load(glob.glob('../../round494/moving/rawm0.407*.npz')[0])
 r,w=data['r'][:round(R/h)],float(data['w']);X=data['A'][:len(r),:9]
 L=len(r);N=4;d=n*(2*N+1);D=L*d
 U=X.copy();U[:,0]-=1;U*=r[:,None,None]
 F=np.array([0]+[j for j in range(1,N+1) for _ in range(2)])[None,:,None]
 W=np.broadcast_to(np.array([1]+[2]*(2*N))[None,:,None]*weights,U.shape).copy()
 Q=w*np.sum(F**2*W*U**2)*h
 G=lap(r,w,h,N,X[-1,0].mean())+sp.diags(np.broadcast_to((w*F)**2,U.shape).ravel())
 T=sp.diags([-1.,2.,-1.],[-1,0,1],shape=(L,L),format='csr')/h**2
 T[0,0]+=1/h**2;T[-1,-1]-=1/h**2
 G=G+sp.kron(T@T,sp.eye(d,format='csc'),format='csc')*h**2/12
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
 return U,w,G,(B+A-Jg).tocsc(),F,W,r
if __name__=='__main__':
 import sys
 for a in sys.argv[1:]:
  dt=float(a)
  try:
   U,w,G,H,F,W,r=setup(dt)
   q=F*np.sin(w*F*dt)/dt
   b=-2*(G@U.ravel()).reshape(U.shape)
   b[:,1:]=0
   V,Y=sp.linalg.spsolve(H,np.stack([b.ravel(),(2*q*U).ravel()],axis=1),permc_spec='NATURAL').T.reshape((2,)+U.shape)
   dot=lambda v:2*np.sum(v*q*U*W)
   den=np.sum(F**2*np.cos(w*F*dt)*U**2*W)
   print('dt',dt,'w',w,'neutral',-dot(V)/(den+dot(Y))/w,flush=True)
  except Exception as exc:print('failed',dt,exc,flush=True)
