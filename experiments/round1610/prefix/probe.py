def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(9601,5,388))
 rows=json.loads(Path(name).read_text())['rows']
 x=rows[0];h=x['h'];d=x['dt'];seed=x['seed']
 rng=np.random.default_rng([1340,seed,3,round(h*10),round(d*1e5)])
 perm=rng.permutation(125)
 X=a[:,0,13:].reshape(-1,3,125)[:,:,perm]
 out=[]
 for row in rows[:2]:
  noise=row['noise']
  Y=(X+rng.uniform(-noise,noise,X.shape))[:2401]
  est,B=continuous(Y,h)
  assert abs(est-row['estimate'])<1e-9 and abs(B-row['B'])<1e-9
  g0,_,v0,ok0,m0,_=original(Y,h,est)
  assert bool(ok0)==row['accepted']
  truth0=truth[np.ix_(perm,perm)]
  g,_,v,ok,margin,_=solve(Y,h,est)
  def err(v):return float(abs(np.sqrt(v/row['truthB'])-1).max()) if np.all(v>0) else 99.
  def good(g,ok,lam,v):return bool(ok and abs(lam-1)<.01 and np.array_equal(g,truth0) and err(v)<.01)
  r=dict(seed=seed,h=h,dt=d,noise=noise,original=good(g0,ok0,est,v0) and row['identified'],estimate=est,margin=margin,reciprocal=bool(np.array_equal(g,g.T)),exact=bool(np.array_equal(g,truth0)),pre=bool(ok),speed=err(v),sparse=good(g,ok,est,v) and row['identified'],qualified=False,wrong=False,passed=False)
  if r['reciprocal'] and margin>=.1:
   fitinfo,u=fit(Y,h,g)
   lam=fitinfo['value']
   g2,_,v2,ok2,m2,_=solve(Y,h,lam)
   accept=bool(ok2 and np.array_equal(g,g2) and u.min()>0 and fitinfo['corr']>.05)
   r.update(lam=lam,corr=fitinfo['corr'],speed2=err(u),refit=err(v2),qualified=accept,wrong=bool(accept and not r['exact']),passed=good(g2,accept,lam,u))
  out.append(r)
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
