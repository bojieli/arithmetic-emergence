from pathlib import Path
import json,hashlib
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(9601,5,388))
 _,h,d,_,probe,seed=Path(name).stem.split('_')
 h=float(h);d=float(d);seed=int(seed)
 rng=np.random.default_rng([1313,seed,int(probe),round(h*10),round(d*1e5)])
 perm=rng.permutation(125)
 rows=[]
 for noise in (1e-6,1e-5):
  errors=rng.uniform(-noise,noise,(9601,3,125))[:2401].copy()
  for j in range(5):
   trace=a[:2401,j,13:].reshape(-1,3,125)[:,:,perm]+errors
   rows.append(dict(lam=j/4,noise=noise,**fit(trace,h)))
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({name:run(name) for name in names},allow_nan=False))
