import numpy as np
from concurrent.futures import ProcessPoolExecutor
import scipy.sparse as sp
X,Y,W,Z=np.indices((5,)*4).reshape(4,-1)
def step(x,y,w,z):return sp.csr_matrix((np.ones(625),(np.arange(625),np.ravel_multi_index((x%5,y%5,w%5,z%5),(5,)*4))),shape=(625,625))
U=sum([step(X+1,Y,W,Z),step(X,Y+1,W,Z+X),step(X,Y,W+1,Z)])
M=(6*sp.eye(625)-U-U.T)/8
def test(args):
 r,A,dt=args
 if r:
  v=np.roll(np.eye(5),1,axis=1)
  _,y=np.linalg.eigh((np.diag(4-2*np.cos(2*np.pi*r*np.arange(5)/5))-v-v.T)/8)
  q=abs(y[X,0])*np.cos(2*np.pi*r*Z/5)
 else:q=np.random.default_rng(373).normal(size=625)
 q-=q.mean();q*=A/q.std()
 e=q@(M@q)/1250
 def E(x,p):
  f=.5*x*x
  return (p@p+f@(M@f))/1250
 x=1+q;p=np.zeros_like(q);E0=E(x,p)
 acc=lambda x:-.5*x*(M@(x*x))
 f=acc(x);err=0;lo=1;ts=[]
 for i in range(1,int(1.6/(dt*np.sqrt(e)))+1):
  y=x.mean()
  p+=.5*dt*f;x+=dt*p;f=acc(x);p+=.5*dt*f
  lo=min(lo,x.min())
  if i%10==0:err=max(err,abs(E(x,p)/E0-1))
  b=[.8,.5][len(ts)]
  if x.mean()<=b:
   ts.append(dt*(i-1+(y-b)/(y-x.mean())))
   if len(ts)==2:break
 ratios=np.array(ts)/np.sqrt(np.array([.4,1])/e)
 return r,A,dt,e,*ts,*ratios,lo,err
with ProcessPoolExecutor(15) as pool:
 for z in pool.map(test,[(r,a,d) for r in [1,2,0] for a in [.08,.04,.02,.01,.005] for d in [.05,.025]]):print(*z)
