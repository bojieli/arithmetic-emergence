from pathlib import Path
import numpy as np,base64,json,hashlib
exec(Path('analyze.py').read_text().split('def run(')[0].replace('solve(trace[:2401],h,lam)','solve(trace[:9601],h,lam)'))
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
def ratio(z):
 p=np.unwrap(np.angle(z[:2401]),axis=0)
 rates=(p[2384:2401]-p[:17])/1192
 avg=rates.mean(axis=0)
 assert (avg>0).all()
 return rates[0]/avg
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(58801,5,388))
 records=json.loads(Path(name).read_text())['rows']
 arrays=[];meta=[]
 for i in (1,2,3,4):
  row=records[11+2*i]
  assert row['stop']==29400 and row['noise']==1e-5
  h,d,seed=row['h'],row['dt'],row['seed']
  rng=np.random.default_rng([1340,seed,i,round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  Y=a[:,i,13:].reshape(-1,3,125)[:,:,perm]
  rng.uniform(-1e-6,1e-6,Y[:9601].shape)
  Y[:9601]+=rng.uniform(-1e-5,1e-5,Y[:9601].shape)
  Y[9601:]+=np.random.default_rng([1341,seed,i,round(h*10),round(d*1e5),100]).uniform(-1e-5,1e-5,Y[9601:].shape)
  est,B=continuous(Y,h)
  for x,y in [(est,row['estimate']),(B,row['B'])]:
   assert (x is None and y is None) or abs(x-y)<1e-8
  est,B=extended(Y,h)
  result=observe(Y,h,est) if B is not None and B>0 else None
  obs=np.full((56385,2),np.nan)
  item=dict(lam=est,B=B,accepted=result is not None,exact=False,inferred=False,readout=False,err=None)
  if result is not None:
   g,b,m,z,gap=result
   exact=bool(np.array_equal(g,truth[np.ix_(perm,perm)]))
   inferred=bool(exact and np.ptp(b)<=.05 and np.max(abs(np.sqrt(b/row['truthB'])-1))<.01)
   age,ok=readout(z)
   q=(a[:,i,13:].reshape(-1,3,125)[:,1]-1)@proj
   ref,valid=readout(q[8:-8]-1j*velocity(q)/mass)
   err=float(abs(age-ref).max())
   item.update(exact=exact,inferred=inferred,err=err,readout=bool(inferred and np.max(abs(m-mass))<1e-8 and ok and valid and err<.05))
   if ok:
    obs=age
    factor=ratio(z)
    truthFactor=ratio(q[8:-8]-1j*velocity(q)/mass)
    item.update(factor=factor.tolist(),adjusted=float(abs(age*factor-ref*truthFactor).max()),ageHash=hashlib.sha256(age.astype('<f8').tobytes()).hexdigest())
  arrays.append(obs);meta.append(item)
 return hashlib.sha256(a).hexdigest(),meta
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
