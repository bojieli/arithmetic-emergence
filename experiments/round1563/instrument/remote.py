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
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(58801,5,388))
 records=json.loads(Path(name).read_text())['rows']
 out=[]
 for i in (2,3,4):
  row=records[11+2*i]
  h,d,seed=row['h'],row['dt'],row['seed']
  rng=np.random.default_rng([1340,seed,i,round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  Y=a[:9601,i,13:].reshape(-1,3,125)[:,:,perm]
  rng.uniform(-1e-6,1e-6,Y.shape)
  Y+=rng.uniform(-1e-5,1e-5,Y.shape)
  est,B=extended(Y,h)
  item=dict(h=h,seed=seed,eps=row['eps'],lam=est,B=B,accepted=False,exact=False)
  out.append(item)
  if B is None or B<=0:continue
  g,_,b,ok,gap,_=solve(Y,h,est)
  if not ok:continue
  fit=refit(Y,h,g,est,B)
  y,x=readings(Y,h,g,est)
  assert np.max(abs((y*x).sum(0)/(x*x).sum(0)-b))<1e-10
  v,corr=instrument(y,x)
  u,_=instrument(*readings(Y,h,g,fit['value']))
  t=row['truthB']
  item.update(accepted=True,exact=bool(np.array_equal(g,truth[np.ix_(perm,perm)])),refined=fit['value'],old=assess(b,t,1.),delayed=assess(v,t,corr),new=assess(u,t,corr))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
