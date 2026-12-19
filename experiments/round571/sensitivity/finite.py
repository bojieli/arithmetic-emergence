from predict import *
from freeze import pred
def solve(X,r,w,c2,target):
 N=X.shape[1]//2;d=X.shape[1]*n;L=len(r);h=r[1]-r[0]
 pin=round(5/h)*d+2*n
 F=np.array([0]+[j for j in range(1,N+1) for _ in range(2)])[None,:,None]**2
 W=np.array([1]+[2]*(2*N))[None,:,None]*weights
 RR=r[:,None,None];coef=np.ones(X.shape);coef[:,0]=c2
 Jg=sp.csc_matrix(([1.],([pin],[pin])),shape=(X.size,X.size))
 X=X.copy()
 for it in range(24):
  U=X.copy();U[:,0]-=1;U*=RR
  G=sp.diags(coef.ravel())@lap(r,w,h,N,X[-1,0].mean())+Jg
  f,_,D=kernel(X,True)
  eq=(G@U.ravel())+(RR*f).ravel()
  den=(F*W*U*U).sum()*h
  Q=w*den
  if np.abs(eq).max()<1e-9 and abs(Q-target)<1e-7:return X,w,it
  H=sp.bsr_matrix((D,np.arange(L),np.arange(L+1)),shape=G.shape)
  S=sp.linalg.spsolve((G+H).tocsc(),np.stack([-eq,(2*w*F*U).ravel()],axis=1),permc_spec='NATURAL')
  A,B=S.T.reshape((2,)+X.shape)
  dot=lambda V:2*w*h*np.sum(W*F*U*V)
  dw=(target-Q-dot(A))/(den+dot(B))
  step=min(1,.004/max(abs(dw),1e-12))
  X+=step*(A+B*dw)/RR;w+=step*dw
 raise ValueError('iteration failed')
def solve_case(job):
 try:trial(job)
 except Exception as exc:print("failed",job,exc,flush=True)
def trial(job):
 profile,c0,cc,v=job
 raw=np.load(glob.glob('../../round494/moving/rawm0.394*_'+str(int(profile=='pure'))+'.npz')[0])
 L,N=400,3
 X,r,w=raw['A'][:L,:2*N+1],raw['r'][:L],float(raw['w'])
 F=np.array([0]+[j for j in range(1,N+1) for _ in range(2)])[None,:,None]**2
 Q=2*w*(r[1]-r[0])*np.sum(weights*F*X**2*r[:,None,None]**2)
 X,w,_=solve(X,r,w,1,Q)
 wbase=w
 d2=(c0/cc)**2; a2=d2+(d2-1)*v**2/(cc**2-v**2)/3
 nstep=int(np.ceil(max(abs(c0-1),abs(cc-1))/.009))
 for x in np.linspace(0,1,nstep+1)[1:]:
  X,w,it=solve(X,r,w,1+x*(d2-1),Q/(1+x*(cc-1))**3)
 X,w2,it=solve(X,r,w,a2,Q/cc**3)
 shift=np.sqrt((1-(v/cc)**2)/(1-v*v))*(w2/w)-1
 print(profile,c0,cc,v,wbase,w,w2,1.e6*(w/wbase-1),1.e6*shift,1.e6*pred(profile,v,c0,cc),flush=True)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 cases=[('mixed',c,1,v) for c,v in [(.98,.434542),(1.02,.435076),(.92,.432703),(1.08,.435156)]]+[('mixed',1,c,.435) for c in [.98,1.02]]+[('pure',c,1,v) for c,v in [(.92,.432332),(1.08,.434922)]]
 with ProcessPoolExecutor(3) as p:list(p.map(solve_case,cases))
