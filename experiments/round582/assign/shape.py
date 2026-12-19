import sys,glob,numpy as np
sys.path.insert(0,'../../round486/mixed')
from mixed import *
def shape(name,r,X,w):
 h=r[1]-r[0];N=X.shape[1]//2;L=len(r);d=n*(2*N+1);rr=r[:,None,None]
 W=np.array([1]+[2]*(2*N))[None,:,None]*weights
 F=np.array([0]+[j for j in range(1,N+1) for _ in range(2)])[None,:,None]
 U=X.copy();U[:,0]-=1;U*=rr
 G=lap(r,w,h,N,X[-1,0].mean())
 pin=round(5/h)*d+2*n
 G=G+sp.csc_matrix(([1.],([pin],[pin])),shape=G.shape)
 H=sp.bsr_matrix((kernel(X,True)[2],np.arange(L),np.arange(L+1)),shape=G.shape)
 rhs=(2*w*F**2*U).ravel()
 b=-2*((G@U.ravel()).reshape(U.shape)+(w*F)**2*U)
 b0=b.copy();b0[:,1:]=0
 V,A,C=sp.linalg.spsolve((G+H).tocsc(),np.stack([rhs,b0.ravel(),(b-b0).ravel()],axis=1),permc_spec='NATURAL').T.reshape((3,)+U.shape)
 del H,G
 Q=w*np.sum(F**2*U**2*W)*h
 DQ=np.sum(F**2*U*(U+2*w*V)*W)*h
 dwdc=lambda Y:-2*w*np.sum(F**2*U*Y*W)*h/DQ
 a,c=dwdc(A),dwdc(C)
 A+=a*V;C+=c*V
 D=-(.5*U+rr*CubicSpline(r,U,axis=0)(r,1))
 print(name,'w',w,'dlnw',a/w,c/w,'common',-3*Q/(w*DQ))
 for k in [1,0,2]:
  sl=slice(max(2*k-1,0),2*k+1)
  scale=40*np.sqrt(.02/max(.415-w,.0001))
  for R in [scale*2,scale*4,500]:
   sel=lambda y:y[r<R,sl]
   ip=lambda Y,Z:(sel(Y)*sel(Z)*W[:,sl]).sum()*h
   norm=lambda Y:ip(Y,Y)**.5
   cp=lambda Y:((Y[0,sl]*U[0,sl]*weights).sum()/(U[0,sl]**2*weights).sum())
   width=lambda Y:ip(Y,rr**2*U)/ip(U,rr**2*U)-ip(Y,U)/ip(U,U)
   coef=lambda Y:ip(Y,D)/ip(D,D)
   v=lambda Y:[cp(Y),width(Y),coef(Y)]
   S=A+C
   print(name,k,'R %.3f'%R,'center width dilation share',*['%.5f'%(x/y) for x,y in zip(v(A),v(S))],'common',*['%.5f'%x for x in v(S)],'normshare,asym,corr',*['%.6f'%x for x in [ip(A,S)/ip(S,S),norm(A-C)/norm(S),ip(A,C)/(norm(A)*norm(C))]],flush=True)
if __name__=='__main__':
 for f in sorted(glob.glob('../../round494/moving/raw*')+glob.glob('../../round486/mixed/rawm0.41*')):
  data=np.load(f);name='pure' if f.endswith('_1.npz') else str(data['w'])
  shape(name,data['r'],data['A'],float(data['w']))
