from pathlib import Path
import numpy as np,base64,json,hashlib
import sys,re
from math import comb
from measure import mass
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
def estimate(X,h,lam):
 result=dict(accepted=False)
 if lam is None:return result
 g,_,ordinary,ok,gap,_=solve(X,h,lam)
 result.update(gap=gap)
 if not ok:return result
 y,x=readings(X,h,g,lam)
 v,corr=instrument(y,x)
 assert np.max(abs((x*y).sum(0)/(x*x).sum(0)-ordinary))<1e-10
 return dict(accepted=True,gap=gap,graph=g,ordinary=ordinary,delayed=v,corr=corr)
def grade(result,perm,t):
 if not result['accepted']:return result
 result['exact']=bool(np.array_equal(result.pop('graph'),truth[np.ix_(perm,perm)]))
 for key in ['ordinary','delayed']:
  b=result.pop(key)
  spread=float(np.ptp(b))
  correct=bool((spread>.05)==(np.ptp(t)>.05))
  err=float(abs(np.sqrt(b/t)-1).max()) if b.min()>0 else None
  valid=key=='ordinary' or result['corr']>=.1
  result[key]=dict(spread=spread,correct=correct,error=err,passed=bool(result['exact'] and valid and correct and err is not None and err<.01),values=b.tolist())
 return result
def run(name,h,d,seed):
 raw=np.memmap(name,dtype='<f8',mode='r')
 T=raw[:750].reshape(6,125)
 a=raw[750:].reshape(9601,6,388)
 B=.95/1.75**2
 assert np.allclose(T[::2],B) and np.allclose(np.sort(T[1::2]),B*np.repeat([.72,.82,.92,1.02,1.12],25)/.92)
 assert np.array_equal(T[1],T[3]) and np.array_equal(T[1],T[5])
 assert np.array_equal(a[0,::2,5:],a[0,1::2,5:]) and np.isfinite(a).all()
 rows=[]
 for i in range(6):
  rng=np.random.default_rng([1566,seed,i//2,round(h*100),round(d*1e5)])
  perm=rng.permutation(125)
  X=a[:,i,13:].reshape(-1,3,125)[:,:,perm]
  X+=rng.uniform(-1e-5,1e-5,X.shape)
  z=a[:,i,5:9:2]+1j*a[:,i,6:9:2]-1j*(a[:,i,9:13:2]+1j*a[:,i,10:13:2])/mass
  steps=np.diff(np.unwrap(np.angle(z),axis=0),axis=0)
  readable=bool((abs(z/z[0])>.05).all() and steps.min()>0 and steps.max()<np.pi)
  lam,_=extended(X,h)
  row=dict(seed=seed,h=h,eps=[.003,.006,.01][i//2],unequal=i%2,readable=readable,energy=float(abs(a[-1,i,0]/a[0,i,0]-1)),lam=lam,truth=T[i,perm].tolist())
  for key,l in [('supplied',1.),('blind',lam)]:
   row[key]=grade(estimate(X,h,l),perm,T[i,perm])
  rows.append(row)
 return dict(sha256=hashlib.sha256(raw).hexdigest(),rows=rows)
if __name__=='__main__':
 print(json.dumps(run(sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4])),allow_nan=False))
