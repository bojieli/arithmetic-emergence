from scipy.interpolate import CubicSpline
from pathlib import Path
src=Path('analyze.py').read_text().split('def run(')[0]
assert src.count('z=q[8:-8]-1j*velocity(q)/m')==1
exec(src.replace('z=q[8:-8]-1j*velocity(q)/m','z=np.stack([q[8:-8]-1j*velocity(q)/m,q[8:-8],q[8:-8]-1j*velocity(q)/(m*trace[8:-8,1].mean(1)[:,None])])').replace('np.stack(readings,axis=1)','np.stack(readings,axis=2)'))
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(9601,5,388))
 rows=json.loads(Path(name).read_text())['rows']
 x=rows[0];h=x['h'];d=x['dt'];seed=x['seed']
 assert x['width']==576
 out=[];ages={};refs={}
 for i in (0,3,4):
  rng=np.random.default_rng([1340,seed,3,round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  clean=a[:,i,13:].reshape(-1,3,125)
  X=clean[:,:,perm]
  q=(clean[:,1]-1)@proj
  ref,valid=readout(q[8:-8]-1j*velocity(q)/mass)
  assert valid
  refs[i]=ref
  for j,noise in enumerate([1e-6,1e-5]):
   observed=X+rng.uniform(-noise,noise,X.shape)
   row=rows[2*i+j]
   assert row['noise']==noise
   if not row['readout'] or not row['identified']:continue
   estimate,B=continuous(observed,h)
   g,b,m,reading,gap=observe(observed,h,estimate)
   age,ok=readout(reading[0])
   assert ok and np.array_equal(g,truth[np.ix_(perm,perm)]) and abs(abs(age-ref).max()-row['error'])<1e-7
   assert abs(age[-1]-[row['age0'],row['age1']]).max()<1e-7
   for k,y in enumerate(reading):
    refz=[q[8:-8]-1j*velocity(q)/mass,q[8:-8],q[8:-8]-1j*velocity(q)/(mass*clean[8:-8,1].mean(1)[:,None])][k]
    reference,valid=readout(refz)
    val,ok=readout(y)
    err=float(abs(val-reference).max())
    ages[i,noise,k]=(val,valid and ok and err<.05,err)
 for noise in [1e-6,1e-5]:
  for i in [3,4]:
   if (i,noise,0) not in ages or (0,noise,0) not in ages:continue
   for k,method in enumerate(['original','direct','local']):
    y,ok,e=ages[i,noise,k]
    z,good,c=ages[0,noise,k]
    for length in (32,120):
     def ratio(y):
      v=y[2*length:]-y[:-2*length]
      assert v.min()>0
      return v[:,0]/v[:,1]
     r=ratio(y)/ratio(z)
     v=1e6*(1-np.sqrt(np.minimum(r,1/r)))
     t=1204+np.arange(len(z))*.5
     tau=t+rows[2*i]['pulse']*incident(t,10.,576)
     assert tau.min()==t.min() and tau.max()==t.max() and np.diff(tau).min()>0
     shifted=CubicSpline(t,z)(tau)
     linear=np.stack([np.interp(tau,t,w) for w in z.T],axis=1)
     def resid(b):
      q=ratio(y)/ratio(b)
      return 1e6*(1-np.sqrt(np.minimum(q,1/q))).max(),np.linalg.norm(np.log(q))/np.linalg.norm(np.log(r))
     peak,rms=resid(shifted)
     out.append(dict(seed=seed,h=h,dt=d,noise=noise,pulse=rows[2*i]['pulse'],length=length,method=method,valid=bool(ok and good),original=v.max(),shifted=peak,linear=resid(linear)[0],rms=rms,reduction=peak/v.max()))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
