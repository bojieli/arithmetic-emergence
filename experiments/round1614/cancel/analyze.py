from pathlib import Path
import numpy as np,base64,json,hashlib

from fit import continuous
from estimator import solve
from measure import *
import sys
import json,re,hashlib
from pathlib import Path
def observe(trace,h,lam):
 graph,_,speed,ok,_,_=solve(trace[:9601],h,lam)
 if not ok:return None
 eig,U=np.linalg.eigh((4*np.eye(125)-graph)/8)
 bands=[np.where(np.abs(eig-l)<1e-9)[0] for l in np.unique(eig.round(11)) if l>1e-9]
 signal=trace[:,1]-1
 energy=np.sum((signal[:2401]@U)**2,axis=0)
 chosen=sorted(bands,key=lambda ix:float(energy[ix].sum()),reverse=True)[:2]
 if len(chosen)!=2:return None
 readings=[];masses=[];gaps=[]
 for ix in sorted(chosen,key=lambda ix:-eig[ix[0]]):
  m=np.sqrt(eig[ix[0]])
  q=signal@U[:,ix]
  z=q[8:-8]-1j*velocity(q)/m
  u=q[0]/np.linalg.norm(q[0])
  v=np.array([-147,360,-450,400,-225,72,-10])@q[:7]/30
  w=v-u*(u@v)
  gap=np.linalg.norm(w)/np.linalg.norm(v)
  if gap<1e-6:return None
  readings.append(z@(u+1j*w/np.linalg.norm(w)))
  masses.append(m);gaps.append(gap)
 return graph,speed,np.array(masses),np.stack(readings,axis=1),min(gaps)
def readout(z):
 p=np.unwrap(np.angle(z),axis=0)
 rates=(p[2384]-p[0])/1192
 age=(p[2400:]-p[2400])/rates
 steps=np.diff(p[2400:],axis=0)
 ok=bool((rates>0).all() and steps.min()>0 and steps.max()<np.pi and (abs(z[2400:])/abs(z[0])).min()>.05)
 return age,ok
def vec(k):
 a=np.fromstring(re.search(k+r'\[\d+\]=\{([^}]+)',Path('graph.h').read_text())[1],sep=',')
 return np.tile(a,5) if len(a)==25 else a.astype(int)
proj=np.stack([vec('r0')+1j*vec('i0'),vec('r1')+1j*vec('i1')],axis=1)/125
truth=np.zeros((125,125),bool)
for k in ['nx','px','ny','py']:truth[np.arange(125),vec(k)]=True
src=Path('fit.py').read_text()
assert src.count('2401')==3
exec(src.replace('def continuous(', 'def extended(').replace('2401','9601'))
solver=Path('estimator.py').read_text()
assert solver.count(' adj=cy-B*cz')==1
exec(solver.replace('def solve(', 'def variant(').replace(' adj=cy-B*cz',''' adj=cy-B*cz
 if method=='average':adj=(adj+adj.T)*.5
 if method in ('joint','sparse'):
  C=U.T@U
  D=U.T@(Y-Z*B)
  eig,V=np.linalg.eigh(C)
  den=eig[:,None]+eig[None,:]
  rhs=D+D.T
  H=V.T@rhs@V
  adj=V@np.divide(H,den,out=np.zeros_like(H),where=den>eig[-1]*9e-12)@V.T
  assert np.linalg.norm(C@adj+adj@C-rhs)<1e-7*np.linalg.norm(rhs)
  assert np.max(abs(adj-adj.T))<1e-5
  adj=(adj+adj.T)*.5
 if method=='sparse':
  np.fill_diagonal(adj,-np.inf)
  order=np.argsort(adj,axis=0)[::-1]
  global ranking
  ranking=order.copy()
  adj=np.zeros_like(adj)
  for j in range(125):
   idx=order[:8,j]
   design=np.column_stack((U[:,idx],Z[:,j]))
   theta,_,rank,_=np.linalg.lstsq(design,Y[:,j],rcond=3e-6)
   assert rank==9
   adj[idx,j]=theta[:-1]
   B[j]=theta[-1]
  adj=.5*(adj+adj.T)'''))
method='sparse'
solve=variant
from estimator import transform
from math import comb
import numpy as np
def refit(X,h,g,initial,B):
 assert g.shape==(125,125) and np.array_equal(g,g.T) and (g.sum(0)==4).all()
 x=X[:,1]
 c=x[8:-8]
 acc=np.zeros_like(c)
 for k in range(1,9):
  coeff=(-1)**(k+1)*2*comb(16,8+k)/(k*k*comb(16,8)*.25)
  acc+=coeff*(x[8+k:len(x)-8+k]-c+x[8-k:len(x)-8-k]-c)
 lap=((10+h)*(X[8:-8,2]-c)+(10-h)*(X[8:-8,0]-c))/(10*h*h)
 def force(lam):
  U,apply,_=transform(c,lam)
  return apply(U@g-4*U)/16
 f0=force(0)
 f1=force(1)-f0
 f2=2*f1-4*(force(.5)-f0)
 f1-=f2
 check=float(abs(f0+initial*(f1+initial*f2)-force(initial)).max())
 assert check<1e-12
 w=(1-(np.arange(-6,7)/6)**2)**6
 w/=w.sum()
 def smooth(y):
  y=y-y.mean(axis=1,keepdims=True)
  return (np.lib.stride_tricks.sliding_window_view(y,13,axis=0)@w).ravel()
 a,b,d=map(smooth,(f0+B*lap-acc,f1,f2))
 coeff=[2*(d@d),3*(b@d),b@b+2*(a@d),a@b]
 roots=[float(t.real) for t in np.roots(coeff) if abs(t.imag)<1e-8]
 def loss(t):
  r=a+t*(b+t*d)
  return float(r@r)
 v=min([0.,1.]+[t for t in roots if 0<t<1],key=loss)
 assert loss(v)<=loss(initial)+1e-12
 return dict(value=v,stationary=min(roots,key=lambda t:abs(t-v)),check=check)
from pathlib import Path
import numpy as np,hashlib,json
from fit import continuous
def partition(X):
 z=X[1:,1]-1
 C=z.T@z
 d=np.diag(C)
 dist=d[:,None]+d[None,:]-2*C
 idx=np.argsort(dist,axis=1)
 M=np.zeros((125,125),dtype=bool)
 M[np.arange(125)[:,None],idx[:,:5]]=True
 if not np.array_equal(M@M,M) or not np.array_equal(M,M.T):return None
 r=np.arange(125)
 margin=float(np.min(dist[r,idx[:,5]]/np.maximum(dist[r,idx[:,4]],1e-20)))
 return M
from estimator import transform
def readings(X,h,g,lam):
 x=X[:,1];c=x[8:-8]
 a=np.zeros_like(c)
 for k in range(1,9):
  w=(-1)**(k+1)*2*comb(16,8+k)/(k*k*comb(16,8)*.25)
  a+=w*(x[8+k:len(x)-8+k]-c+(x[8-k:len(x)-8-k]-c))
 lap=((10+h)*(X[8:-8,2]-c)+(10-h)*(X[8:-8,0]-c))/(10*h*h)
 U,apply,_=transform(c,lam)
 w=(1-(np.arange(-6,7)/6)**2)**6
 w/=w.sum()
 def avg(v):return np.lib.stride_tricks.sliding_window_view(v,13,axis=0)@w
 return avg(a-apply(U@g-4*U)/16),avg(lap)
def instrument(y,x):
 z=(x[64:]+x[:-64])/2
 x=x[32:-32];y=y[32:-32]
 den=(x*z).sum(0)
 corr=abs(den)/np.sqrt((x*x).sum(0)*(z*z).sum(0))
 return (y*z).sum(0)/den,float(corr.min())
def assess(v,truthB,corr):
 ok=bool(min(v)>0 and corr>=.1)
 err=np.sqrt(v/truthB)-1 if min(v)>0 else None
 return dict(ok=bool(ok and np.ptp(v)<=.05 and abs(err).max()<.01),bias=float(np.median(err)) if err is not None else None,worst=float(abs(err).max()) if err is not None else None,spread=float(np.ptp(v)),corr=corr)
def ratio(z):
 p=np.unwrap(np.angle(z[:2401]),axis=0)
 rates=(p[2384:2401]-p[:17])/1192
 avg=rates.mean(axis=0)
 assert (avg>0).all()
 return rates[0]/avg
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(58801,5,388))
 h,d,seed=float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4])
 assert np.isfinite(a).all() and (a[0,:,13:]==a[0,0,13:]).all()
 assert np.max(abs(a[0,:,:5]-a[0,0,:5]))<1e-10
 assert np.max(abs(a[0,:,5:13]-a[0,0,5:13]))<1e-12
 control=hashlib.sha256(a[:,0].tobytes()).hexdigest()
 prev=Path('../ae1570')/Path(name).name
 assert prev.is_file()
 if prev.is_file():
  before=np.memmap(prev,dtype='<f8',mode='r',shape=a.shape)
  assert hashlib.sha256(before[:,0].tobytes()).hexdigest()==control
 arrays=[];meta=[]
 for i in range(5):
  rng=np.random.default_rng([1340,seed,3,round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  Y=a[:,i,13:].reshape(-1,3,125)[:,:,perm]
  rng.uniform(-1e-6,1e-6,Y[:9601].shape)
  Y[:9601]+=rng.uniform(-1e-5,1e-5,Y[:9601].shape)
  Y[9601:]+=np.random.default_rng([1341,seed,3,round(h*10),round(d*1e5),100]).uniform(-1e-5,1e-5,Y[9601:].shape)
  M=partition(Y[:2401])
  gram=None
  if M is not None:
   residual=(Y[0]-1)@(np.eye(125)-M/5)
   gram=(residual@residual.T).tolist()
  truthB=.95/1.75**2
  est,B=extended(Y,h)
  result=observe(Y,h,est) if B is not None and B>0 else None
  obs=np.full((56385,2),np.nan)
  item=dict(lam=est,B=B,accepted=result is not None,exact=False,inferred=False,readout=False,err=None)
  if result is not None:
   g,b,m,z,gap=result
   exact=bool(np.array_equal(g,truth[np.ix_(perm,perm)]))
   inferred=bool(exact and np.ptp(b)<=.05 and np.max(abs(np.sqrt(b/truthB)-1))<.01)
   age,ok=readout(z)
   q=(a[:,i,13:].reshape(-1,3,125)[:,1]-1)@proj
   ref,valid=readout(q[8:-8]-1j*velocity(q)/mass)
   err=float(abs(age-ref).max())
   item.update(exact=exact,inferred=inferred,err=err,readout=bool(inferred and np.max(abs(m-mass))<1e-8 and ok and valid and err<.05))
   fit=refit(Y[:9601],h,g,est,B)
   u,corr=instrument(*readings(Y[:9601],h,g,fit['value']))
   speed=assess(u,truthB,corr)
   item.update(value=fit['value'],speed=speed,quality=bool(np.max(abs(m-mass))<1e-8 and ok and valid and err<.05))
   if ok:
    obs=age
    factor=ratio(z)
    truthFactor=ratio(q[8:-8]-1j*velocity(q)/mass)
    item.update(factor=factor.tolist(),adjusted=float(abs(age*factor-ref*truthFactor).max()),ageHash=hashlib.sha256(age.astype('<f8').tobytes()).hexdigest())
  X=a[:,i]
  z=X[:,5:9:2]+1j*X[:,6:9:2]-1j*(X[:,9:13:2]+1j*X[:,10:13:2])/mass
  p=np.unwrap(np.angle(z),axis=0)
  site=(p[2400:]-p[2400])/((p[2400]-p[0])/1200)
  steps=np.diff(p,axis=0)
  item.update(gram=gram,group=bool(M is not None and np.array_equal(M,perm[:,None]%25==perm[None,:]%25)),core=bool((abs(z/z[0])>.05).all() and steps.min()>0 and steps.max()<np.pi),retention=float(X[:,2].min()/X[0,1]),charge=float(abs(X[:,4]/X[0,4]-1).max()),energy=float(abs(X[-1,0]/X[0,0]-1)),launch=float(X[0,0]),initialCharge=float(X[0,4]),initialInternal=float(X[0,1]))
  arrays.append(np.concatenate((site,obs)));meta.append(item)
 data=np.array(arrays,dtype='<f8').tobytes()
 return dict(control=control,checked=prev.is_file(),sha256=hashlib.sha256(a).hexdigest(),ages=base64.b64encode(data).decode(),check=hashlib.sha256(data).hexdigest(),rows=meta)
if __name__=='__main__':print(json.dumps(sample(sys.argv[1]),allow_nan=False))
