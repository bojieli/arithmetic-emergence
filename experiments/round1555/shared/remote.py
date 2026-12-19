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
  for method0,args in [('old',()),('shared',(B,))]:
   g,_,speed,ok,gap,_=(solve if not args else shared)(Y,h,lam,*args)
   fit=refit(Y,h,g,lam,B) if ok else {}
   target=truth[np.ix_(perm,perm)]
   missed=int((~np.take_along_axis(target,ranking[:8],axis=0)).sum())-500
   out.append(dict(seed=seed,target=row['lam'],method=method0,gap=gap,missed=missed,missing=int((target&~g).sum()),symmetric=bool(np.array_equal(g,g.T)),accepted=ok,exact=bool(ok and np.array_equal(g,target)),speed=bool(ok and np.ptp(speed)<=.05 and abs(np.sqrt(speed/.95)-1).max()<.01),**fit))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
