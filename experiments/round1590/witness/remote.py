def columns(x):return np.column_stack([x,x[:,0]-x[:,1]])
def phase(z):return np.unwrap(np.angle(z),axis=0)
def rates(z):
 p=phase(z)
 cal=(p[2384]-p[0])/1192
 freq=(p[12001:]-p[9601:-2400])/1200
 return freq,cal,columns(freq/cal-1)
def peak(r):return float(abs(r).max())
from scipy.optimize import linprog
def optimize(freq,start,n,loc):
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
   active=[]
   for k in np.flatnonzero(res.ineqlin.marginals< -1e-12):
    row=idx[k%len(idx)]
    arm=int(k//len(idx))
    here=loc if loc!='pooled' else ('core' if row<n else 'remote')
    active.append(dict(location=here,time=1204.+.5*(start+row%n),f=float(f[row]),g=float(g[row]),component=arm%3,sign=1 if arm<3 else -1))
   return dict(active=active,lower=max(float(lower),individual),upper=upper,individual=individual,x=float(x),y=float(y),windows=len(ix))
  ix.update(err.argmax(0).tolist())
 raise ValueError('no convergence')
def series(q):
 p=phase(q[8:-8]-1j*velocity(q)/mass)
 t=np.arange(2385)*.5-596
 fit=t@p[:2385]/(t@t)
 endpoint=(p[2384]-p[0])/1192
 return (p[4800:]-p[2400:-2400])/1200,fit,endpoint
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(19201,5,388))
 records=json.loads(Path(name).read_text())['rows']
 out=[]
 for i in range(5):
  row=records[2*i]
  h,d,seed=row['h'],row['dt'],row['seed']
  u=a[:,i]
  q=u[:,5:9:2]+1j*u[:,6:9:2]
  core=series(q)
  remote=series((u[:,13:].reshape(-1,3,125)[:,1]-1)@proj)
  for label,start in [('all',0),('late',7201)]:
   for loc,series0 in [('core',core),('remote',remote),('pooled',None)]:
    if series0 is not None:
     freq,fit0,original=series0
     freq=freq[start:]
    else:
     freq=np.vstack([s[0][start:] for s in (core,remote)])
     fit0=(core[1]+remote[1])/2
     original=(core[2]+remote[2])/2
    out.append(dict(h=h,dt=d,seed=seed,target=row['lam'],interval=label,loc=loc,endpoint=peak(columns(freq/original-1)),regression=peak(columns(freq/fit0-1)),**optimize(freq,start,len(core[0])-start,loc)))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
