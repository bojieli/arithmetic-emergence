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
 for w,ends in [(0,[17403.5,18003.5,17405.5,18006.5]),(24,[17408.5,18024,17410.5,18027])]:
  def value(i,t):
   k=int((t-4)*2)
   return fsum(phases[i][k-w:k+w+1])/(2*w+1)
  u,v,x,y=[value(j//2,t) for j,t in enumerate(ends)]
  out.append([w,x-u,v-y])
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
