def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(9601,5,388))
 records=json.loads(Path(name).read_text())['rows']
 out=[]
 for i in range(5):
  row=records[2*i+1]
  h,d,seed=row['h'],row['dt'],row['seed']
  rng=np.random.default_rng([1334,seed,int(name.split('_')[4]),round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  Y=a[:,i,13:].reshape(-1,3,125)[:,:,perm]
  rng.uniform(-1e-6,1e-6,Y.shape)
  Y+=rng.uniform(-1e-5,1e-5,Y.shape)
  old,oldB=continuous(Y,h)
  assert abs(old-row['estimate'])<1e-8 and abs(oldB-row['B'])<1e-8
  lam,B=extended(Y,h)
  g,_,speed,ok,_,_=solve(Y,h,lam)
  fit=refit(Y,h,g,lam,B) if ok else {}
  out.append(dict(h=h,dt=d,seed=seed,target=row['lam'],lam=lam,B=B,accepted=ok,exact=bool(ok and np.array_equal(g,truth[np.ix_(perm,perm)])),**fit))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
