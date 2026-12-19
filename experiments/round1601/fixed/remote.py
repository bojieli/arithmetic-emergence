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
    t={(3,32):1946,(4,32):2074,(3,120):1995,(4,120):1875.5}[i,length]
    k=int((t-1204)*2)
    def delta(y):
     return y[k-24+2*length:k+25+2*length]-y[k-24:k+25]
    def bound(a,b):
     r=(a[...,0]*b[...,1])/(a[...,1]*b[...,0])
     return 1e6*(1-np.sqrt(np.minimum(r,1/r)))
    f,g=delta(ages[i,noise]),delta(ages[0,noise])
    v=bound(f,g)
    out.append(dict(seed=seed,h=h,dt=d,noise=noise,pulse=rows[2*i]['pulse'],length=length,start=t,fixed=v[24],minimum=v[16:33].min(),average=bound(f.mean(0),g.mean(0)),design=seed==145 and h==.5 and d==.0625 and noise==1e-6))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
