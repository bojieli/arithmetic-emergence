from pathlib import Path
exec(Path('analyze.py').read_text().split('def run(')[0])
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
   age,ok=readout(reading)
   assert ok and np.array_equal(g,truth[np.ix_(perm,perm)]) and abs(abs(age-ref).max()-row['error'])<1e-7
   assert abs(age[-1]-[row['age0'],row['age1']]).max()<1e-7
   ages[i,noise]=age
 for noise in [1e-6,1e-5]:
  for i in [3,4]:
   if (i,noise) not in ages or (0,noise) not in ages:continue
   for length in (32,120):
    for start in (1204,2600):
     def ratio(y):
      v=y[(start-1204)*2:]
      z=v[length*2:]-v[:-length*2]
      return z[:,0]/z[:,1]
     def paired(y,z):
      r=ratio(y)/ratio(z)
      return 1e6*(1-np.sqrt(np.minimum(r,1/r)))
     ref=paired(refs[i],refs[0])
     v=paired(ages[i,noise],ages[0,noise])
     out.append(dict(seed=seed,h=h,dt=d,noise=noise,pulse=rows[2*i]['pulse'],length=length,start=start,peak=v.max(),witness=v[ref.argmax()],clean=ref.max(),when=start+.5*int(v.argmax())))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
