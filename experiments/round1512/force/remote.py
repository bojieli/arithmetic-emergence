from pathlib import Path
import numpy as np,base64,json,hashlib
exec(Path('analyze.py').read_text().split('def run(')[0].replace('solve(trace[:2401],h,lam)','solve(trace[:9601],h,lam)'))
src=Path('fit.py').read_text()
assert src.count('2401')==3
exec(src.replace('def continuous(', 'def extended(').replace('2401','9601'))
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(58801,5,388))
 records=json.loads(Path(name).read_text())['rows']
 arrays=[];meta=[]
 for i in (2,3,4):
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
   if ok:obs=age
  arrays.append(obs);meta.append(item)
 return hashlib.sha256(a).hexdigest(),[base64.b64encode(np.array(arrays,dtype='<f8').tobytes()).decode(),meta]
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
