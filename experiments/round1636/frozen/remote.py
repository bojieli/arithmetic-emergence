maps={"core": [[1000069.1351488327, 217.98277770061873, -243.6559542135677, 999900.6386436905, -119.94440465724995, -58.70089623057622], 454.74708295081143], "sensor": [[999929.5192671588, 150.21489268048634, -23.910658903362137, 999766.3182363092, -133.5496278852279, 117.37264830810801], 306.39687409985345]}
from pathlib import Path
exec(Path('analyze.py').read_text().split('def stats(')[0])
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(19201,5,388))
 out=[]
 for index,row in enumerate(json.loads(Path(name).read_text())["rows"]):
  u=a[:,index]
  q=u[:,5:9:2]+1j*u[:,6:9:2]
  v=u[:,9:13:2]+1j*u[:,10:13:2]
  r=(u[:,13:].reshape(-1,3,125)[:,1]-1)@proj
  for site,z in [('core',(q-1j*v/mass)[8:-8]),('sensor',r[8:-8]-1j*velocity(r)/mass)]:
   p=np.unwrap(np.angle(z),axis=0)
   delta=p[4800:]-p[2400:-2400]
   assert delta.min()>0
   valid=row['core'] and row['retention']>=.5 and row['charge']<.001 and row['energy']<=1e-5 and (site=='core' or row['far'])
   t=4+1200*(p-p[0])/[480.413,416.719]
   coeff,train=maps[site]
   basis=np.stack([4800*((t-4800)/4800)**k for k in (1,2,3)],axis=2)
   age=(basis*np.array(coeff).reshape(2,3)).sum(2)*1e-6
   forward=bool(np.diff(age,axis=0).min()>0)
   for duration in (600,1200):
    k=2*duration
    first,b=((age[2400+k:]-age[2400:-k])/duration).T
    errors=[float(1e6*abs(g).max()) for g in (first-1,b-1,first-b)]
    if index==4 and duration==1200 and name=='1.25_0.5_0.125_1_1_3801.out':assert abs(max(errors)-train)<1e-5
    out.append(dict(site=site,lam=row['lam'],duration=duration,valid=valid,first=errors[0],second=errors[1],diff=errors[2],maximum=max(errors),forward=forward,passed=valid and forward and max(errors)<=500))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
