import numpy as np,base64,json,hashlib
from pathlib import Path
exec(Path('analyze.py').read_text().split('def run(')[0])
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r').reshape(-1,5,388)
 digest=hashlib.sha256(a).hexdigest()
 records=json.loads(Path(name).read_text())['rows']
 arrays=[];ratios=[]
 for i in ([2,3] if training else [2,3,4]):
  row,=[r for r in records if r['stop']==29400 and r['noise']==1e-6 and r['eps']==[0,.001,.003,.006,.01][i]]
  h,d,seed=row['h'],row['dt'],row['seed']
  X=a[:58801,i]
  z=X[:,5:9:2]+1j*X[:,6:9:2]-1j*(X[:,9:13:2]+1j*X[:,10:13:2])/mass
  p=np.unwrap(np.angle(z),axis=0)
  site=(p[2400:]-p[2400])/((p[2400]-p[0])/1200)
  rng=np.random.default_rng([1340,seed,i,round(h*10),round(d*1e5)])
  Y=X[:,13:].reshape(-1,3,125)[:,:,rng.permutation(125)]
  Y[:9601]+=rng.uniform(-1e-6,1e-6,Y[:9601].shape)
  Y[9601:]+=np.random.default_rng([1341,seed,i,round(h*10),round(d*1e5),10]).uniform(-1e-6,1e-6,Y[9601:].shape)
  result=observe(Y,h,row['estimate']) if row['B'] is not None and row['B']>0 else None
  assert (result is not None)==row['accepted']
  obs=np.full((56385,2),np.nan)
  if row['readable']:
   obs,ok=readout(result[3])
   assert ok and obs.shape==(56385,2)
   r=diff(obs)-1
   assert max(abs(abs(r).max()-row['individual']),abs(abs(r[:,0]-r[:,1]).max()-row['pair']))<1e-8
  p=np.unwrap(np.angle(result[3][:2401]),axis=0)
  rates=(p[2384:2401]-p[:17])/1192
  ratios.append((rates[0]/rates.mean(axis=0)).tolist())
  if training:assert row['readout']
  for u in (site,obs):arrays.append((u[::2] if training else u).ravel())
 return digest,hashlib.sha256(np.concatenate(arrays).astype('<f8').tobytes()).hexdigest(),ratios
print(json.dumps({n:sample(n) for n in names}))
