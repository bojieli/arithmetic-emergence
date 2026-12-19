maps={"core": [[1000069.1351488327, 217.98277770061873, -243.6559542135677, 999900.6386436905, -119.94440465724995, -58.70089623057622], 454.74708295081143], "sensor": [[999929.5192671588, 150.21489268048634, -23.910658903362137, 999766.3182363092, -133.5496278852279, 117.37264830810801], 306.39687409985345]}
from pathlib import Path
exec(Path('analyze.py').read_text().split('def stats(')[0])
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(19201,5,388))
 out=[]
 for index,row in enumerate(json.loads(Path(name).read_text())["rows"]):
  if index!=4:continue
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
   T=np.arange(len(age)-2400)*.5
   X,Y=age[2400:].T
   for label,e in [('first',X-T),('second',Y-T),('difference',X-Y)]:
    worst=(0,0,0)
    for sign in (1,-1):
     f=sign*e-.0005*T
     prefix=np.minimum.accumulate(f)
     start=np.searchsorted(-prefix,-f,side='right')
     gap=np.arange(len(T))-start
     j=int(gap.argmax())
     worst=max(worst,(int(gap[j]),int(start[j]),j))
    size,i,j=worst
    if size:assert abs(e[j]-e[i])>.0005*(T[j]-T[i])-1e-10
    if size+1<len(T):
     for sign in (1,-1):
      f=sign*e-.0005*T
      assert (f[size+1:]-np.minimum.accumulate(f)[:-size-1]).max()<=1e-10
    def maximum(k):return float(2e6*abs(e[k:]-e[:-k]).max()/k)
    out.append(dict(site=site,valid=valid,forward=forward,label=label,longest=size/2,start=T[i]+1204,end=T[j]+1204,short=maximum(1200),standard=maximum(2400)))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
