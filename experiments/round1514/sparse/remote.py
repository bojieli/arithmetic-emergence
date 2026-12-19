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
def sample(name):
 global method
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(58801,5,388))
 records=json.loads(Path(name).read_text())['rows']
 arrays=[];meta=[]
 for i in (2,3,4):
  row=records[11+2*i]
  assert row['stop']==29400 and row['noise']==1e-5
  h,d,seed=row['h'],row['dt'],row['seed']
  rng=np.random.default_rng([1340,seed,i,round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  Y=a[:9601,i,13:].reshape(-1,3,125)[:,:,perm]
  rng.uniform(-1e-6,1e-6,Y[:9601].shape)
  Y[:9601]+=rng.uniform(-1e-5,1e-5,Y[:9601].shape)
  est,B=continuous(Y,h)
  for x,y in [(est,row['estimate']),(B,row['B'])]:
   assert (x is None and y is None) or abs(x-y)<1e-8
  est,B=extended(Y,h)
  target=truth[np.ix_(perm,perm)]
  for method in ['joint','sparse']:
   item=dict(eps=row['eps'],lam=est,B=B,method=method,ok=False,exact=False,inferred=False,miss=None,margin=None)
   if B is not None and B>0:
    g,_,b,ok,gap,_=variant(Y,h,est)
    exact=np.array_equal(g,target)
    item.update(ok=bool(ok),exact=bool(exact),miss=int(np.sum(target&~g)),margin=float(gap),inferred=bool(ok and exact and np.ptp(b)<=.05 and np.max(abs(np.sqrt(b/row['truthB'])-1))<.01))
    if method=='sparse':
     item['worst']=int(np.max(np.argsort(ranking,axis=0)[target]))+1
   meta.append(item)
 return hashlib.sha256(a).hexdigest(),meta
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
