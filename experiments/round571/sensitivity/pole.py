from predict import *
from scipy.sparse.linalg import eigsh
def calc(L,N):
 raw=np.load(glob.glob('../../round494/moving/rawm0.407*.npz')[0])
 X,r,w=raw['A'][:L,:2*N+1],raw['r'][:L],float(raw['w'])
 d=n*(2*N+1);h=.5
 U=X.copy();U[:,0]-=1;U*=r[:,None,None]
 G=lap(r,w,h,N,X[-1,0].mean())
 pin=round(5/h)*d+2*n
 G=G+sp.csc_matrix(([1.],([pin],[pin])),shape=G.shape)
 H=sp.bsr_matrix((kernel(X,True)[2],np.arange(L),np.arange(L+1)),shape=G.shape)
 J=(G+H).tocsc()
 F=np.array([0]+[j for j in range(1,N+1) for _ in range(2)])[None,:,None]
 V=sp.linalg.spsolve(J,(2*w*F**2*U).ravel(),permc_spec='NATURAL').reshape(U.shape)
 sub=np.arange(L*d).reshape(U.shape)[:,3:5].ravel()
 W=np.tile(np.sqrt(weights),2*L)
 A=sp.diags(W)@J[sub,:][:,sub]@sp.diags(1/W)
 lam,Z=eigsh(A,16,sigma=0)
 b=(W*V[:,3:5].ravel())@Z
 p=(W*U[:,3:5].ravel())@Z
 res=8*w*2*h*p*b
 print(L,N,'RMSradius, lambda, period, dQ harmonic projection')
 for j in np.argsort(abs(res))[::-1][:8]:
  print('%.3f %.8g %.2f %.5g'%(np.linalg.norm((r[:,None]*Z[:,j].reshape(L,-1))),lam[j],2*np.pi*4*w/abs(lam[j]),res[j]))
 print('total',sum(res))
for l,k in [(800,3),(1000,4)]:calc(l,k)
