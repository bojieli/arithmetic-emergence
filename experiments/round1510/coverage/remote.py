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
  for t in (1200,4800,12000,24000):
   if B is None or B<=0:
    arrays.append(dict(eps=row['eps'],t=t,ok=False,exact=False,inferred=False,margin=None,identified=row['identified']))
    continue
   g,_,b,ok,gap,_=solve(Y[:2*t+1],h,est)
   exact=bool(np.array_equal(g,truth[np.ix_(perm,perm)]))
   inferred=bool(ok and exact and np.ptp(b)<=.05 and np.max(abs(np.sqrt(b/row['truthB'])-1))<.01)
   if t==1200:
    assert bool(ok)==row['accepted']
    assert (bool(ok) and exact)==row['exact'] and inferred==row['inferred']
   arrays.append(dict(eps=row['eps'],t=t,ok=bool(ok),exact=exact,inferred=inferred,margin=float(gap),identified=row['identified']))
 return hashlib.sha256(a).hexdigest(),arrays
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
