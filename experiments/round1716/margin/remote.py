from pathlib import Path
exec(Path('analyze.py').read_text().split('def stats(')[0])
from math import prod,fsum
nodes=list(range(-8,9))
weights=np.array([0. if not k else 2/k*prod(-j/(k-j) for j in nodes if j and j!=k) for k in nodes])
assert abs(weights@nodes-2)<1e-12
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(38401,5,388))
 phases=[]
 for arm in [2,1]:
  q=(a[:,arm,138:263]-1)@proj[:,0]
  v=np.convolve(q,weights[::-1],mode='valid')
  z=q[8:-8]-1j*v/mass[0]
  inc=np.angle(z[1:]/z[:-1])
  assert inc.min()>0 and inc.max()<np.pi
  phases.append(np.r_[0,np.cumsum(inc.astype(np.longdouble))]*1200/480.413)
 out=[]
 for w in (0,24):
  u,v=[np.lib.stride_tricks.sliding_window_view(p,2*w+1).mean(-1)[29792-w:38361-w] for p in phases]
  assert len(u)==8569
  start=v[4:]-u[:-4]
  end=u[:-6]-v[6:]
  i=int(start[4800:5301].argmax())+4800
  j=int(end[i+1200:6701].argmax())+i+1200
  out.append(dict(w=w,i=i,j=j,p=float(start[i]),q=float(end[j]),starts=start[4800:5301].astype(float).tolist(),ends=end[6000:6701].astype(float).tolist()))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
