from predict import *
from compare import *
def norm_der(name,r,X,w):
 h=r[1]-r[0];N=X.shape[1]//2;L=len(r);d=n*(2*N+1);rr=r[:,None,None]
 W=np.array([1]+[2]*(2*N))[None,:,None]*weights
 F=np.array([0]+[j for j in range(1,N+1) for _ in range(2)])[None,:,None]
 U=X.copy();U[:,0]-=1;U*=rr
 G=lap(r,w,h,N,X[-1,0].mean())
 pin=round(5/h)*d+2*n
 G=G+sp.csc_matrix(([1.],([pin],[pin])),shape=G.shape)
 f,ff,D=kernel(X,True)
 H=sp.bsr_matrix((D,np.arange(L),np.arange(L+1)),shape=G.shape)
 rhs=(2*w*F**2*U).ravel()
 rn=(-2*(G@U.ravel()).reshape(U.shape));rn[:,1:]=0
 V,N0=sp.linalg.spsolve((G+H).tocsc(),np.stack([rhs,rn.ravel()],axis=1),permc_spec='NATURAL').T.reshape((2,)+U.shape)
 del D,H,G
 Q=w*np.sum(F**2*U**2*W)*h
 DQ=np.sum(F**2*U*(U+2*w*V)*W)*h
 D0=2*w*np.sum(F**2*U*N0*W)*h
 dwdc=-D0/DQ
 Ln=lambda v:np.sum(U[0,1:3]*v[0,1:3]*weights)/np.sum(U[0,1:3]**2*weights)
 a,b=Ln(V),Ln(N0)
 print(name,'dw/dc',dwdc,'dlnA/dc at fixed Q',b+a*dwdc,'dlnA/dlnw',a*w,'dlnA/dlnQ',a*Q/DQ)
 return b+a*dwdc,a*w
if __name__=='__main__':
 for f in sorted(glob.glob('../../round494/moving/raw*')):
  data=np.load(f);name='pure' if f.endswith('_1.npz') else 'weak' if data['w']>.4 else 'mixed'
  norm_der(name,data['r'],data['A'],float(data['w']))
