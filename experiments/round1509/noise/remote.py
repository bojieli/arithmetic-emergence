from pathlib import Path
import numpy as np,base64,json,hashlib
exec(Path('analyze.py').read_text().split('def run(')[0])
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(58801,5,388))
 records=json.loads(Path(name).read_text())['rows']
 arrays=[]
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
  result=observe(Y,h,est) if B is not None and B>0 else None
  assert (result is not None)==row['accepted']
  obs=np.full((56385,2),np.nan)
  if result is not None:
   age,ok=readout(result[3])
   assert bool(ok)==row['readable']
   r=diff(age)-1
   assert max(abs(abs(r).max()-row['individual']),abs(abs(r[:,0]-r[:,1]).max()-row['pair']))<1e-8
   if ok:obs=age
  arrays.append(obs)
 return hashlib.sha256(a).hexdigest(),base64.b64encode(np.array(arrays,dtype='<f8').tobytes()).decode()
print(json.dumps({n:sample(n) for n in names}))
