from estimator import transform
def readings(X,h,g,lam):
 x=X[:,1];c=x[8:-8]
 a=np.zeros_like(c)
 for k in range(1,9):
  w=(-1)**(k+1)*2*comb(16,8+k)/(k*k*comb(16,8)*.25)
  a+=w*(x[8+k:len(x)-8+k]-c+(x[8-k:len(x)-8-k]-c))
 lap=((10+h)*(X[8:-8,2]-c)+(10-h)*(X[8:-8,0]-c))/(10*h*h)
 U,apply,_=transform(c,lam)
 w=(1-(np.arange(-6,7)/6)**2)**6
 w/=w.sum()
 def avg(v):return np.lib.stride_tricks.sliding_window_view(v,13,axis=0)@w
 return avg(a-apply(U@g-4*U)/16),avg(lap)
def instrument(y,x):
 z=(x[64:]+x[:-64])/2
 x=x[32:-32];y=y[32:-32]
 den=(x*z).sum(0)
 corr=abs(den)/np.sqrt((x*x).sum(0)*(z*z).sum(0))
 return (y*z).sum(0)/den,float(corr.min())
def assess(v,truthB,corr):
 ok=bool(min(v)>0 and corr>=.1)
 err=np.sqrt(v/truthB)-1 if min(v)>0 else None
 return dict(ok=bool(ok and np.ptp(v)<=.05 and abs(err).max()<.01),bias=float(np.median(err)) if err is not None else None,worst=float(abs(err).max()) if err is not None else None,spread=float(np.ptp(v)),corr=corr)
def ratio(z):
 p=np.unwrap(np.angle(z[:2401]),axis=0)
 rates=(p[2384:2401]-p[:17])/1192
 avg=rates.mean(axis=0)
 assert (avg>0).all()
 return rates[0]/avg
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(58801,5,388))
 records=json.loads(Path(name).read_text())['rows']
 arrays=[];meta=[]
 for trial in range(6):
  i=1
  row=records[11+2*i]
  assert row['stop']==29400 and row['noise']==1e-5
  h,d,seed=row['h'],row['dt'],row['seed']
  rng=np.random.default_rng([1340,seed,i,round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  Y=a[:9601,i,13:].reshape(-1,3,125)[:,:,perm]
  rng.uniform(-1e-6,1e-6,Y[:9601].shape)
  if trial>=2:rng=np.random.default_rng([1571,seed,trial,round(h*1000)])
  Y+=rng.uniform(-1e-5,1e-5,Y.shape)
  if trial==1:
   order=np.random.default_rng([1571,seed,1]).permutation(125)
   Y=Y[:,:,order];perm=perm[order]
  est,B=extended(Y,h)
  X=Y[:9601]
  g,_,_,ok,gap,_=variant(X,h,est)
  target=truth[np.ix_(perm,perm)]
  def digest(g):
   p=np.argsort(perm)
   return hashlib.sha256(g[np.ix_(p,p)].tobytes()).hexdigest()
  r=dict(trial=trial,firstHash=digest(g),seed=seed,h=h,old=ok,gap=gap,missing=int((target&~g).sum()),stage=0,marked=None)
  if not ok:
   g,_,_,ok,gap,_=prune(X,h,est)
   r['stage']=1
   if not ok:
    marked=(g&g.T).sum(axis=0)<4
    r.update(stage=2,marked=int(marked.sum()))
    g,_,_,ok,gap,_=repair(X,h,est,marked)
  r.update(finalHash=digest(g),accepted=ok,margin=gap,exact=bool(ok and np.array_equal(target,g)),speed=False)
  if ok:
   fit=refit(X,h,g,est,B)
   u,corr=instrument(*readings(X,h,g,fit['value']))
   r.update(speed=assess(u,row['truthB'],corr)['ok'])
  meta.append(r)
 return hashlib.sha256(a).hexdigest(),meta
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
