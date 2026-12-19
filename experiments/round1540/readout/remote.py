import numpy as np,json,hashlib
from pathlib import Path
exec(Path('analyze.py').read_text().split('def run(')[0])
source=Path('calibrate.py').read_text()
assert source.count(' return result')==1
exec(source.replace('def mapped(', 'def signed(').replace(' return result',' return out[:,0]-out[:,1]'))
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(58801,5,388))
 data=json.loads(Path(name).read_text())['rows']
 curves=[];checks=[]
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
  def project(x,U):
   q=(x[:,1]-1)@U
   z=q[8:-8]-1j*velocity(q)/mass
   y,valid=readout(z)
   p=np.unwrap(np.angle(z),axis=0)
   return y,(p[2384]-p[0])/1192,valid
  c,rc,vc=project(clean,proj)
  n,rn,vn=project(Y,proj[perm])
  if not vc or not vn:break
  checks.append(abs(float(abs(c-age).max())-r['error']))
  g=np.stack([signed(x,'observer',h) for x in [c,n,n*rn/rc,age]])
  checks.append(abs(float(abs(g[3]).max())-r['predobserverGap']))
  curves.append(g)
 out=None
 if len(curves)==3:
  x,y,z=curves
  err=x+(91/27)*(y-x)-z
  c,n,t,b=err
  out=dict(zip(['clean','noisy','cleanRate','blind'],map(float,abs(err).max(axis=1))))
  out.update(noise=float(abs(n-c).max()),rateFixed=float(abs(t-c).max()),basis=float(abs(b-n).max()))
 assert max(checks,default=0)<1e-8
 return hashlib.sha256(a).hexdigest(),dict(result=out,checks=checks)
print(json.dumps({n:run(n) for n in names},allow_nan=False))
