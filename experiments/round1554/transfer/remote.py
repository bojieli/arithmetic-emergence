def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(58801,5,388))
 records=json.loads(Path(name).read_text())['rows']
 out=[]
 for i in [1,2,3,4]:
  row=records[11+2*i]
  h,d,seed=row['h'],row['dt'],row['seed']
  perm=np.random.default_rng([1340,seed,i,round(h*10),round(d*1e5)]).permutation(125)
  Y=a[:9601,i,13:].reshape(-1,3,125)[:,:,perm]
  rng=np.random.default_rng([1340,seed,i,round(h*10),round(d*1e5)])
  assert np.array_equal(perm,rng.permutation(125))
  rng.uniform(-1e-6,1e-6,Y.shape)
  Y+=rng.uniform(-1e-5,1e-5,Y.shape)
  lam,B=extended(Y,h)
  ok=False
  if B is not None and B>0:g,_,speed,ok,_,_=solve(Y,h,lam)
  fit=refit(Y,h,g,lam,B) if ok else {}
  out.append(dict(lam=lam,B=B,accepted=ok,exact=bool(ok and np.array_equal(g,truth[np.ix_(perm,perm)])),**fit))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
