from pathlib import Path
import hashlib,json,sys,re
from measure import *
from scipy.interpolate import CubicSpline
def vec(k):
 a=np.fromstring(re.search(k+r'\[\d+\]=\{([^}]+)',Path('graph.h').read_text())[1],sep=',')
 return np.tile(a,5) if len(a)==25 else a.astype(int)
proj=np.stack([vec('r0')+1j*vec('i0'),vec('r1')+1j*vec('i1')],axis=1)/125
table=np.fromfile('/dev/shm/ae1605/table.bin',dtype='<f8').reshape(2,-1,2)
assert hashlib.sha256(table).hexdigest()=='13f8df83befaafb160c028112f99eb0a60cbc6b2919350cc305325beb396bafd'
models=[CubicSpline(table[0,:,j],np.arange(7185)*.5,extrapolate=False) for j in range(2)]
def rms(y):return float(np.sqrt(np.mean(abs(y)**2)))
def evaluate(a,b):
 result={}
 match=float(abs(a[:,:3,5:]-b[:,:3,5:]).max())
 result['match']=match
 assert match<1e-8
 assert not np.any(a[0,3:,5:13]) and not np.any(a[0,3:,13:]-1)
 def signal(v):
  q=(v[:,:,138:263]-1)@proj
  return q[8:-8]-1j*velocity(q)/mass
 z=signal(a)
 base=signal(b[:,:4])
 physical=True
 for arr in [a[:,:3],b[:,:4]]:
  q=arr[:,:,5:9:2]+1j*arr[:,:,6:9:2]
  v=arr[:,:,9:13:2]+1j*arr[:,:,10:13:2]
  zz=q-1j*v/mass
  dp=np.diff(np.unwrap(np.angle(zz),axis=0),axis=0)
  physical=bool(physical and dp.min()>0 and dp.max()<np.pi and abs(zz/zz[0]).min()>.05 and (arr[:,:,2]/arr[0,:,1]).min()>=.5 and abs(arr[:,:,4]/arr[0,:,4]-1).max()<.001 and abs(arr[-1,:,0]/arr[0,:,0]-1).max()<=1e-5)
 result['physical']=physical
 def phase(y):return np.unwrap(np.angle(y),axis=0)
 p=phase(base[:,0]);cal=(p[2384]-p[0])/1192
 def age(y):
  if not np.isfinite(y).all():return None
  p=phase(y);dp=np.diff(p,axis=0)
  if not(dp.min()>0 and dp.max()<np.pi and abs(y/y[0]).min()>.05):return None
  raw=(p[2400:-32]-p[2400])/cal
  mapped=np.stack([m(raw[:,j]) for j,m in enumerate(models)],axis=1)
  if not np.isfinite(mapped).all() or np.diff(mapped,axis=0).min()<=0:return None
  return mapped[4192:]
 truth=[age(y) for y in base.transpose(1,0,2)]
 if any(y is None for y in truth):
  result['valid']=False
  return result
 x,y,w,ab=truth
 target=ab-y-w+x
 result.update(valid=True,total=rms(target),peak=float(abs(target).max()))
 s=z[:,1]+z[:,2]-z[:,0]
 defect=base[:,3]-s
 segment=slice(2400+4192,-32)
 result['complex']=rms(defect[segment])
 for k,signal0 in [('sum',s),('moving',s+z[:,3]),('stationary',s+z[:,4])]:
  pred=age(signal0)
  result[k+'Valid']=pred is not None
  result[k+'Complex']=rms((signal0-base[:,3])[segment])/result['complex'] if np.isfinite(signal0).all() else None
  if pred is not None:
   error=pred-ab
   result[k+'Miss']=rms(error)/result['total']
   result[k+'Peak']=float(abs(error).max())
 return result
if __name__=='__main__':
 name=Path(sys.argv[1]);ref=Path('../ae1607')/name.name
 a,b=[np.memmap(f,dtype='<f8',mode='r',shape=(9601,5,388)) for f in [name,ref]]
 digest=hashlib.sha256(b).hexdigest()
 assert digest==json.loads(ref.with_suffix('.out').read_text())['sha256']
 r=evaluate(a,b)
 r.update(sha256=hashlib.sha256(a).hexdigest(),reference=digest,h=float(sys.argv[2]),dt=float(sys.argv[3]),seed=int(sys.argv[4]))
 print(json.dumps(r,allow_nan=False))
