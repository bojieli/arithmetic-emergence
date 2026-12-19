import numpy as np,json,hashlib
from pathlib import Path
exec(Path('analyze.py').read_text().split('def run(')[0])
source=Path('calibrate.py').read_text()
assert source.count(' return result')==1
exec(source.replace('def mapped(', 'def signed(').replace(' return result',' return out[:,0]-out[:,1]'))
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(58801,5,388))
 data=json.loads(Path(name).read_text())['rows']
 curves=[];checks=[];rates=[]
 for i in range(2,5):
  r=data[10+2*i]
  if not r['readable']:break
  h,d,seed=r['h'],r['dt'],r['seed']
  rng=np.random.default_rng([1340,seed,i,round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  clean=a[:,i,13:].reshape(-1,3,125)
  Y=clean[:,:,perm]
  Y[:9601]+=rng.uniform(-1e-6,1e-6,Y[:9601].shape)
  Y[9601:]+=np.random.default_rng([1341,seed,i,round(h*10),round(d*1e5),10]).uniform(-1e-6,1e-6,Y[9601:].shape)
  result=observe(Y,h,r['estimate'])
  age,ok=readout(result[3])
  assert ok
  q=(clean[:,1]-1)@proj
  z=q[8:-8]-1j*velocity(q)/mass
  c,valid=readout(z)
  if not valid:break
  checks.append(abs(float(abs(c-age).max())-r['error']))
  def clocks(signal,baseline):
   p=np.unwrap(np.angle(signal),axis=0)
   u=(p[2384:2401]-p[:17])/1192
   avg=u.mean(axis=0)
   assert (avg>0).all()
   return [signed(v,'observer',h) for v in (baseline,baseline*u[0]/avg)],np.stack([u[0],avg])
  ref,rc=clocks(z,c)
  obs,ro=clocks(result[3],age)
  rates.append(abs(ro/rc-1))
  checks.append(abs(float(abs(obs[0]).max())-r['predobserverGap']))
  curves.append(np.array([ref,obs]))
 out=None
 if len(curves)==3:
  x,y,z=curves
  pred=x+(91/27)*(y-x)
  out={}
  for label,v in [('measured',pred[1]-z[1]),('target',pred[1]-z[0]),('reading',z[1]-z[0]),('clean',pred[0]-z[0])]:
   out[label],out[label+'Avg']=map(float,abs(v).max(axis=1))
  out['rate'],out['rateAvg']=map(float,np.max(rates,axis=(0,2)))
 assert max(checks,default=0)<1e-8
 return hashlib.sha256(a).hexdigest(),dict(result=out,checks=checks)
print(json.dumps({n:run(n) for n in names},allow_nan=False))
