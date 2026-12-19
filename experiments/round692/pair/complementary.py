from static import *
from scipy.optimize import newton
from scipy.sparse.linalg import splu
def search(law,p,odd,N,L,j0,start):
 q=10.87868 if law=='b' else 10.92607
 z=np.load(f'{law}_0.5_{N}_{q}.npz')
 w=float(z['w']);r=z['r'][:L];h=r[1]-r[0]
 n=2 if odd else 3
 A=mixed.unpack(z['A'][:L,:2*N+1])
 D=E.neutral.copy()
 D=np.array([[1,-1,0],[-1,2,-1],[0,-2,2]])/8
 D0=D.copy()
 if odd:D=np.array([[3,-1],[-1,2]])/8
 W=np.sqrt(np.array([2,2,1])[:n])
 def mass(j,p=0):
  c=2*j%5
  b=h1 if c in [1,4] else h2
  i=p*pow(int(c),-1,5)%5
  if law=='s' and c in [1,4] and i in [0,1]:i=1-i
  return sorted(b)[i]
 def M(j):
  return np.eye(n)*mass(j,p) if j%5 else D+np.eye(n)*(1-np.cos(2*np.pi*p/5))/4
 def base(j):
  return np.eye(3)*mass(j) if j%5 else D0
 jj=np.arange(-N,N+1);d=len(jj)*n
 H=np.zeros((L,len(jj),n,len(jj),n),complex)
 for i in jj:
  for j in jj:
   for t in A:
    if i-j-t not in A:continue
    a,b=A[t],A[i-j-t]
    h1a=((a*b)@base(i-j).T)[:,:n,None]*np.eye(n)*.5
    h2a=b[:,:n,None]*M(j+t)*a[:,None,:n]
    H[:,i+N,:,j+N,:]+=h1a+h2a
 T=sp.diags([-1.,2.,-1.],[-1,0,1],shape=(L,L),format='csr')/h**2
 T[0,0]+=1/h**2
 G=sp.kron(T,sp.eye(d))+sp.bsr_matrix((H.reshape(L,d,d),np.arange(L),np.arange(L+1)),shape=(L*d,L*d))
 masses,V=np.linalg.eigh(np.stack([M(j)*W[:,None]/W for j in jj]))
 u=np.zeros((L,len(jj),n),complex);u[:,j0+N,0]=r*A[1][:,0];u=u.ravel()
 def fun(z,save=False):
  f=w*jj+1j*z
  a=f[:,None]**2-masses*A[0][-1].mean()**2
  k=np.where(a.real>0,np.sign(f.real[:,None])*np.sqrt(a),1j*np.sqrt(-a))
  ghost=np.exp(2j*np.arcsin(h*k/2))/h**2
  mat=sp.block_diag([sp.coo_matrix((v*g)@v.T*W/W[:,None]) for g,v in zip(ghost,V)])
  J=G-sp.diags(np.tile(np.repeat(f*f,n),L))-sp.block_diag((sp.csr_matrix((L*d-d,L*d-d)),mat))
  x=splu(J.tocsc(),permc_spec='NATURAL').solve(u)
  if save:
   X=x.reshape(L,len(jj),n)*W
   flux=h*np.sum(ghost.imag*abs(np.einsum('kj,kji->ki',X[-1],V))**2,axis=1)
   action=f.real*h*np.sum(abs(X)**2,axis=(0,2))
   print(law,p,odd,N,L,j0,z.real,z.imag,'balance',-flux.sum()/(2*action.sum()),'leader',jj[abs(action).argmax()],'flux',jj[abs(flux).argmax()],'action',action.sum()/np.sum(abs(action)),flush=True)
  return 1/(u.conj()@x)
 z=newton(fun,1e-6+1j*start,x1=1.5e-6+1j*start,tol=1e-11,maxiter=20)
 fun(z,True)
if __name__=='__main__':
 for N,L in [(4,360),(5,500)]:
    for odd in [False,True]:
        for law,p,j0,start in [('b',0,1,.8111),('s',0,1,.8129),('s',0,2,.209),('s',1,-2,-.462),('b',0,2,.46),('b',1,-2,-.21)]:
            try:search(law,p,odd,N,L,j0,start)
            except Exception as e:print('fail',law,p,j0,str(e)[:100])
