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
 for i in (1,):
  row=records[11+2*i]
  assert row['stop']==29400 and row['noise']==1e-5
  h,d,seed=row['h'],row['dt'],row['seed']
  rng=np.random.default_rng([1340,seed,i,round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  Y=a[:,i,13:].reshape(-1,3,125)[:,:,perm]
  rng.uniform(-1e-6,1e-6,Y[:9601].shape)
  Y[:9601]+=rng.uniform(-1e-5,1e-5,Y[:9601].shape)
  Y[9601:]+=np.random.default_rng([1341,seed,i,round(h*10),round(d*1e5),100]).uniform(-1e-5,1e-5,Y[9601:].shape)
  est,B=continuous(Y,h)
  for x,y in [(est,row['estimate']),(B,row['B'])]:
   assert (x is None and y is None) or abs(x-y)<1e-8
  est,B=extended(Y,h)
  global solve
  g,_,_,ok,_,_=variant(Y[:9601],h,est)
  assert not ok
  a1=prune(Y[:9601],h,est)
  if not a1[3]:a1=repair(Y[:9601],h,est,(a1[0]&a1[0].T).sum(axis=0)<4)
  assert a1[3]
  solve=lambda *args:a1
  result=observe(Y,h,est) if B is not None and B>0 else None
  obs=np.full((56385,2),np.nan)
  item=dict(lam=est,B=B,accepted=result is not None,exact=False,inferred=False,readout=False,err=None)
  if result is not None:
   g,b,m,z,gap=result
   exact=bool(np.array_equal(g,truth[np.ix_(perm,perm)]))
   inferred=bool(exact and np.ptp(b)<=.05 and np.max(abs(np.sqrt(b/row['truthB'])-1))<.01)
   age,ok=readout(z)
   q=(a[:,i,13:].reshape(-1,3,125)[:,1]-1)@proj
   ref,valid=readout(q[8:-8]-1j*velocity(q)/mass)
   err=float(abs(age-ref).max())
   item.update(exact=exact,inferred=inferred,err=err,readout=bool(inferred and np.max(abs(m-mass))<1e-8 and ok and valid and err<.05))
   fit=refit(Y[:9601],h,g,est,B)
   u,corr=instrument(*readings(Y[:9601],h,g,fit['value']))
   speed=assess(u,row['truthB'],corr)
   item.update(value=fit['value'],speed=speed,quality=bool(np.max(abs(m-mass))<1e-8 and ok and valid and err<.05))
   if ok:
    obs=age
    factor=ratio(z)
    truthFactor=ratio(q[8:-8]-1j*velocity(q)/mass)
    item.update(factor=factor.tolist(),adjusted=float(abs(age*factor-ref*truthFactor).max()),ageHash=hashlib.sha256(age.astype('<f8').tobytes()).hexdigest())
  item["ages"]=base64.b64encode(obs.astype("<f8").tobytes()).decode();meta.append(item)
 return hashlib.sha256(a).hexdigest(),meta
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
