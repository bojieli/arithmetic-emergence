import numpy as np
from dual_rank import system,json,Path
from dual_signal import history
s=np.sqrt(8/5)*1.e-8
def run(d):
 Q=np.array(system(d));J,g=Q[:-1,:],Q[-1,:]
 C=J.T*(.006/s);G=g*.006*1.e6
 U,S,V=np.linalg.svd(C,full_matrices=False)
 b=1/(1+S*S)
 M=U*(S*np.sqrt(b))
 n,m=M.shape
 eta=1.e-6
 a=np.r_[np.zeros(m),np.max(abs(G))*1.1]
 def evalf(a,mu,grad=False):
  z,t=a[:-1],a[-1]
  r=G-M@z
  P=t-r;R=t+r
  if min(P.min(),R.min())<=0:return np.inf
  q=b*z;u=np.sqrt(z@q+eta**2)
  val=u+t-mu*np.sum(np.log(P)+np.log(R))
  if not grad:return val
  x=1/P;y=1/R
  du=q/u
  dz=du-mu*(M.T@(x-y))
  dt=1-mu*np.sum(x+y)
  H=np.empty((m+1,m+1))
  h=mu*(x*x+y*y)
  H[:m,:m]=(np.diag(b)-np.outer(du,du))/u+M.T@(h[:,None]*M)
  H[m,:m]=H[:m,m]=mu*(M.T@(x*x-y*y))
  H[m,m]=h.sum()
  return val,np.r_[dz,dt],H,mu*(x-y)
 best=np.inf;low=0.
 for mu in np.geomspace(a[-1]/n,1.e-9,36):
  for j in range(60):
   val,grad,H,w=evalf(a,mu,True)
   delta=np.linalg.solve(H,grad)
   step=grad@delta
   if step<1.e-17:break
   scale=1
   for _ in range(60):
    if evalf(a-scale*delta,mu)<val-.01*scale*step:break
    scale*=.5
   else:break
   a-=scale*delta
  y=V.T@(np.sqrt(b)*a[:-1])
  score=np.linalg.norm(y)+np.max(abs(G-C@y))
  if score<best:
   best=score
   weights=y/(s*1.e6)
  _,_,_,w=evalf(a,mu,True)
  w/=max(np.linalg.norm(w,1),np.linalg.norm(C.T@w))
  if G@w>low:
   low=G@w
   profile=w.copy()
 v=.003*profile*min(.99999999999,.9/np.linalg.norm(C.T@profile))
 n=520*d
 r,t=v.reshape(2,n//2+1)@np.cos(2*np.pi/n*np.outer(np.arange(n//2+1),np.arange(n)))
 z,p=history(d,r,t)
 h,q=history(d,-r,-t)
 print(d,low,best,2*g@v,np.linalg.norm(2*J@v)/s,p-q,np.linalg.norm(z-h)/s,flush=True)
 return dict(lower=low*1.e-6,upper=best*1.e-6,weights=weights.tolist(),pair=v.tolist(),l1=float(np.linalg.norm(v,1)),
  forecast=float(2*g@v),target=p-q,distance=float(np.linalg.norm(z-h)/s),linear=float(np.linalg.norm(2*J@v)/s))
if __name__=='__main__':Path('opt.json').write_text(json.dumps({d:run(d) for d in (1,2,3)},indent=1))
