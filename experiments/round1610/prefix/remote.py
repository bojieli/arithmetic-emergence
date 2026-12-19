from pathlib import Path
import numpy as np,base64,json,hashlib
exec(Path('analyze.py').read_text().split('def run(')[0])
original=solve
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
def fit(X,h,g):
 y0,x=readings(X,h,g,0.)
 yh,_=readings(X,h,g,.5)
 y1,_=readings(X,h,g,1.)
 quad=2*(y1+y0-2*yh)
 lin=y1-y0-quad
 z=(x[64:]+x[:-64])/2
 xx=x[32:-32]
 den=(xx*z).sum(0)
 def proj(y):
  v=y[32:-32]
  b=(v*z).sum(0)/den
  return b,(v-b*xx).ravel()
 (a,A),(b,B),(c,C)=map(proj,(y0,lin,quad))
 roots=[float(r.real) for r in np.roots([2*(C@C),3*(B@C),B@B+2*(A@C),A@B]) if abs(r.imag)<1e-8]
 def loss(t):
  e=A+t*(B+t*C)
  return float(e@e)
 t=min([0.,1.]+[v for v in roots if 0<v<1],key=loss)
 check=float(abs(y0+.37*(lin+.37*quad)-readings(X,h,g,.37)[0]).max())
 u,corr=instrument(*readings(X,h,g,t))
 error=float(abs(u-a-t*(b+t*c)).max())
 assert check<1e-11 and error<1e-9
 return dict(value=t,stationary=min(roots,key=lambda v:abs(v-t)) if roots else None,check=check,error=error,corr=corr),u
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(9601,5,388))
 rows=json.loads(Path(name).read_text())['rows']
 x=rows[0];h=x['h'];d=x['dt'];seed=x['seed']
 rng=np.random.default_rng([1340,seed,3,round(h*10),round(d*1e5)])
 perm=rng.permutation(125)
 X=a[:,0,13:].reshape(-1,3,125)[:,:,perm]
 out=[]
 for row in rows[:2]:
  noise=row['noise']
  Y=(X+rng.uniform(-noise,noise,X.shape))[:2401]
  est,B=continuous(Y,h)
  assert abs(est-row['estimate'])<1e-9 and abs(B-row['B'])<1e-9
  g0,_,v0,ok0,m0,_=original(Y,h,est)
  assert bool(ok0)==row['accepted']
  truth0=truth[np.ix_(perm,perm)]
  g,_,v,ok,margin,_=solve(Y,h,est)
  def err(v):return float(abs(np.sqrt(v/row['truthB'])-1).max()) if np.all(v>0) else 99.
  def good(g,ok,lam,v):return bool(ok and abs(lam-1)<.01 and np.array_equal(g,truth0) and err(v)<.01)
  r=dict(seed=seed,h=h,dt=d,noise=noise,original=good(g0,ok0,est,v0) and row['identified'],estimate=est,margin=margin,reciprocal=bool(np.array_equal(g,g.T)),exact=bool(np.array_equal(g,truth0)),pre=bool(ok),speed=err(v),sparse=good(g,ok,est,v) and row['identified'],qualified=False,wrong=False,passed=False)
  if r['reciprocal'] and margin>=.1:
   fitinfo,u=fit(Y,h,g)
   lam=fitinfo['value']
   g2,_,v2,ok2,m2,_=solve(Y,h,lam)
   accept=bool(ok2 and np.array_equal(g,g2) and u.min()>0 and fitinfo['corr']>.05)
   r.update(lam=lam,corr=fitinfo['corr'],speed2=err(u),refit=err(v2),qualified=accept,wrong=bool(accept and not r['exact']),passed=good(g2,accept,lam,u))
  out.append(r)
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
