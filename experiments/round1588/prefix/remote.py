def columns(x):return np.column_stack([x,x[:,0]-x[:,1]])
def phase(z):return np.unwrap(np.angle(z),axis=0)
def rates(z):
 p=phase(z)
 cal=(p[2384]-p[0])/1192
 freq=(p[12001:]-p[9601:-2400])/1200
 return freq,cal,columns(freq/cal-1)
def peak(r):return float(abs(r).max())
from scipy.optimize import linprog
def optimize(freq):
 assert freq.min()>0
 top=freq.max(0);bottom=freq.min(0)
 individual=float(((top-bottom)/(top+bottom)).max())
 f,g=freq.T
 ix=set(np.r_[freq.argmax(0),freq.argmin(0)].tolist())
 for iteration in range(100):
  idx=sorted(ix)
  a,b=f[idx],g[idx]
  z=np.zeros(len(a));one=z+1
  mat=np.vstack([np.column_stack([a,z]),np.column_stack([z,b]),np.column_stack([a,-b])])
  target=np.r_[one,one,z]
  lhs=np.vstack([mat,-mat])
  bounds=np.r_[target,-target]
  res=linprog([0.,0.,1.],A_ub=np.column_stack([lhs,-np.ones(len(lhs))]),b_ub=bounds,bounds=(0,None),method='highs',options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
  assert res.success
  x,y,lower=res.x
  err=abs(columns(freq*np.array([x,y])-1))
  upper=float(err.max())
  assert upper+1e-9>=individual and min(x,y)>0
  if abs(upper-lower)<1e-8:
   return dict(lower=max(float(lower),individual),upper=upper,individual=individual,x=float(x),y=float(y),windows=len(ix))
  ix.update(err.argmax(0).tolist())
 raise ValueError('no convergence')
def series(q):
 p=phase(q[8:-8]-1j*velocity(q)/mass)
 t=np.arange(2385)*.5-596
 fit=t@p[:2385]/(t@t)
 endpoint=(p[2384]-p[0])/1192
 return (p[4800:]-p[2400:-2400])/1200,fit,endpoint
def peakrate(x):
 return float(max(abs(x).max(),abs(x[:,0]-x[:,1]).max()))
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(19201,5,388))
 records=json.loads(Path(name).read_text())['rows']
 out=[]
 for i in range(5):
  row=records[2*i]
  h,d,seed=row['h'],row['dt'],row['seed']
  rng=np.random.default_rng([1560,seed,int(name.split('_')[4]),round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  clean=a[:,i,13:].reshape(-1,3,125)
  X=clean[:,:,perm]
  u=a[:,i]
  z=u[:,5:9:2]+1j*u[:,6:9:2]-1j*(u[:,9:13:2]+1j*u[:,10:13:2])/mass
  p=np.unwrap(np.angle(z),axis=0)
  rate=(p[4800:]-p[2400:-2400])/(p[2400]-p[0])-1
  assert abs(peakrate(rate)-max(row[k] for k in ['ordinary','central','firstpair']))<1e-9
  site=series(u[:,5:9:2]+1j*u[:,6:9:2])[0]
  for j,noise in enumerate([1e-6,1e-5]):
   r=records[2*i+j]
   Y=X+rng.uniform(-noise,noise,X.shape)
   old,oldB=continuous(Y,h)
   for val,key in [(old,'estimate'),(oldB,'B')]:
    assert (val is None and r[key] is None) or abs(val-r[key])<1e-8
   P=Y[:9601]
   lam,B=extended(P,h)
   t=dict(seed=seed,h=h,dt=d,noise=noise,target=r['lam'],physical=r['physical'],lateSite=peakrate(rate[7201:]),baseline=r['joint'],initial=lam,B=B,first=False,accepted=False,exact=False,inferred=False,identified=False,readout=False,timing=False,late=False,joint=False)
   out.append(t)
   if B is None or B<=0 or lam is None:continue
   result=prune(P,h,lam)
   t['first']=result[3]
   if not t['first']:
    g=result[0]
    result=repair(P,h,lam,(g&g.T).sum(axis=0)<4)
   g,_,speed,ok,gap,_=result
   if not ok:continue
   t.update(refit(P,h,g,lam,B))
   t['accepted']=True
   t['exact']=bool(np.array_equal(g,truth[np.ix_(perm,perm)]))
   t['inferred']=bool(t['exact'] and np.ptp(speed)<=.05 and abs(np.sqrt(speed/.95)-1).max()<.01)
   t['identified']=bool(abs(t['value']-r['lam'])<.01 and abs(np.sqrt(B/.95)-1)<.01)
   reading=read_graph(Y,h,g,speed)
   if reading is None:continue
   age,valid=readout(reading[3])
   q=(clean[:,1]-1)@proj
   ref,validref=readout(q[8:-8]-1j*velocity(q)/mass)
   err=float(abs(age-ref).max())
   t['readout']=bool(valid and validref and t['inferred'] and abs(reading[2]-mass).max()<1e-8 and err<.05)
   drift=diff(age)-1
   t.update(err=err,rate=peakrate(drift),lateRate=peakrate(drift[7201:]))
   t['timing']=t['readout'] and t['rate']<=.0005
   t['late']=t['readout'] and max(t['lateRate'],t['lateSite'])<=.0005
   t['joint']=t['timing'] and t['physical'] and t['identified']
   p=phase(reading[3])
   measured=(p[4800:]-p[2400:-2400])/1200
   assert measured.shape==site.shape
   assert abs(peak(columns(measured[7201:]/((p[2384]-p[0])/1192)-1))-t['lateRate'])<1e-9
   for label,train in [('observer',measured[:4785]),('pooled',np.vstack([site[:4785],measured[:4785]]))]:
    fit=optimize(train)
    inv=np.array([fit['x'],fit['y']])
    core=peak(columns(site[7201:]*inv-1))
    far=peak(columns(measured[7201:]*inv-1))
    t[label]=dict(train=fit['upper'],core=core,far=far,worst=max(core,far),passed=bool(t['identified'] and t['readout'] and max(core,far)<=.0005))
 return hashlib.sha256(a).hexdigest(),out
src=Path('analyze.py').read_text()
exec('def read_graph(trace,h,graph,speed):\n'+src[src.index(' eig,U='):src.index('def readout')])
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
