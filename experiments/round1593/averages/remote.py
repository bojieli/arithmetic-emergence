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
def stats(z):
 p=np.unwrap(np.angle(z),axis=0)
 d=p[4800:]-p[2400:-2400]
 assert np.all(d>0)
 def bound(a):
  r=a[:,0]/a[:,1]
  return float(1e6*(1-np.sqrt(r.min()/r.max())))
 out={}
 r=d[:,0]/d[:,1]
 contributions=np.log(d[r.argmax()]/d[r.argmin()])
 out.update(first=float(1e6*contributions[0]),second=float(-1e6*contributions[1]))
 for span in [0,4,8,16,24,48]:
  n=2*span+1
  avg=np.lib.stride_tricks.sliding_window_view(d,n,axis=0).mean(2)
  out['raw'+str(span)]=bound(d[n-1:])
  out['avg'+str(span)]=bound(avg)
  if span in [0,24]:out['opt'+str(span)]=1e6*optimize(avg/1200)['upper']
 return out
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(19201,5,388))
 records=json.loads(Path(name).read_text())['rows']
 out=[]
 for i in range(5):
  row=records[2*i]
  u=a[:,i]
  q=u[:,5:9:2]+1j*u[:,6:9:2]
  v=u[:,9:13:2]+1j*u[:,10:13:2]
  remote=(u[:,13:].reshape(-1,3,125)[:,1]-1)@proj
  for loc,z in [('exact',(q-1j*v/mass)[8:-8]),('core',q[8:-8]-1j*velocity(q)/mass),('remote',remote[8:-8]-1j*velocity(remote)/mass)]:
   out.append(dict(seed=row['seed'],h=row['h'],dt=row['dt'],target=row['lam'],loc=loc,**stats(z)))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
