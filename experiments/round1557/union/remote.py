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
  g,_,speed,ok,gap,_=prune(Y,h,lam)
  fit=refit(Y,h,g,lam,B) if ok else {}
  target=truth[np.ix_(perm,perm)]
  misses={'miss'+str(len(order)):int(500-np.take_along_axis(target,order,axis=0).sum()) for order in stages}
  misses.update({"union"+str(len(order)):int((target&~mask).sum()) for order,mask in zip(stages,unions,strict=True)})
  out.append(dict(seed=seed,target=row['lam'],gap=gap,original=int(500-np.take_along_axis(target,ranking[:8],axis=0).sum()),missing=int((target&~g).sum()),symmetric=bool(np.array_equal(g,g.T)),accepted=ok,exact=bool(ok and np.array_equal(g,target)),speed=bool(ok and np.ptp(speed)<=.05 and abs(np.sqrt(speed/.95)-1).max()<.01),**misses,**fit))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
