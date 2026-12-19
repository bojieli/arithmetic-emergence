import sys,glob
sys.path.insert(0,'../../round486/mixed')
from mixed import *
def derive(name,r,X,w):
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
 V=sp.linalg.spsolve((G+H).tocsc(),rhs,permc_spec='NATURAL').reshape(U.shape)
 del D,H,G
 def inner(B,C):return np.sum(B*C*W,axis=(0,2))*h
 def grad(B):return np.concatenate((np.sqrt(2)*B[:1],np.diff(B,axis=0)),axis=0)/h
 DQ=inner(F*U,F*(U+2*w*V)).sum()
 Q=w*inner(F*U,F*U).sum()
 Gk=inner(grad(U),grad(U));dGk=2*inner(grad(U),grad(V))
 alpha=dGk[0]/(3*w*DQ)
 v=.435
 print(name,N,L,'w Q Qprime G0 Gc G0prime gradient_fraction alpha beta',*[float(x) for x in (w,Q,DQ,Gk[0],Gk[1:].sum(),dGk[0],Gk[0]/Gk.sum(),alpha,1-alpha)],flush=True)
 print('v=.435 fractional sensitivity neutral charged',*[v*v/(1-v*v)*a for a in (alpha,1-alpha)],flush=True)
 return alpha
if __name__=='__main__':
 for f in sorted(glob.glob('../../round494/moving/raw*')):
  data=np.load(f);name='pure' if f.endswith('_1.npz') else 'weak' if data['w']>.4 else 'mixed'
  for L,N in ((1000,4),(500,4),(500,3)):
   derive(name,data['r'][:L],data['A'][:L,:2*N+1],float(data['w']))
