def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(9601,5,388))
 records=json.loads(Path(name).read_text())['rows']
 out=[]
 for i in range(1):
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
  g,_,speed,ok,gap,_=prune(Y,h,lam)
  target=truth[np.ix_(perm,perm)]
  assert not ok
  marked=(g&g.T).sum(axis=0)<4
  original=int((target&~g).sum())
  cand=np.zeros_like(g)
  np.put_along_axis(cand,stages[-1],True,axis=0)
  cand|=marked[:,None]&marked[None,:]
  g,_,speed,accepted,newgap,_=repair(Y,h,lam,marked)
  fit=refit(Y,h,g,lam,B) if accepted else {}
  out.append(dict(seed=seed,original=original,gap=gap,marked=int(marked.sum()),excluded=int((target&~cand).sum()),newgap=newgap,accepted=accepted,exact=bool(accepted and np.array_equal(target,g)),speed=bool(accepted and np.ptp(speed)<=.05 and abs(np.sqrt(speed/.95)-1).max()<.01),**fit))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
