def incident(t,r,width,center,null=False):
 c=np.sqrt(.95/4)
 lo=np.maximum(-1,(t-r/c-center)/width)
 hi=np.minimum(1,(t+r/c-center)/width)
 ix=lo<hi
 x,w=np.polynomial.legendre.leggauss(10)
 u=(lo[ix,None]*(1-x)+hi[ix,None]*(1+x))/2
 v=np.zeros_like(t)
 v[ix]=width**2*(hi[ix]-lo[ix])*c/(4*r)*(((1-u*u)**6*(.47915742374995507*(1-15*u*u) if null else 1))@w)/(12/np.sqrt(11)*(10/11)**5)
 return v

from pathlib import Path
exec(Path('analyze.py').read_text().split('def stats(')[0])
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(38401,5,388))
 rows=json.loads(Path(name).read_text())['rows']
 h=float(name.split('_')[1])
 r=10.;c=np.sqrt(.95/4);s=r/c
 base=(a[:,0,13:].reshape(-1,3,125)-1)@proj
 def interp(t):
  x=t*2;j=np.floor(x).astype(int);u=x-j
  assert j.min()>=2 and j.max()+3<len(a)
  z=0
  for k in range(-2,4):
   w=np.ones_like(x)
   for m in range(-2,4):
    if k!=m:w*=((u-m)/(k-m))
   z=z+w[:,None,None]*base[j+k]
  return z
 def rms(x):return np.sqrt(np.mean(abs(x)**2,axis=0))
 out=[]
 for i in range(1,5):
  w=576
  t=12000+.5*np.arange(-2*w,2*w+1)
  idx=(t*2).astype(int)
  eps=.02 if i%2 else -.02
  def shift(t):return eps*w*np.maximum(0.,1-((t-12000)/w)**2)**6/(12/np.sqrt(11)*(10/11)**5)
  scale=1+(shift(t+s)-shift(t-s))/(2*s)
  offset=r*(scale-1)/h
  assert abs(offset).max()<=1.
  def spatial(z):
   u=offset[:,None]
   return scale[:,None]*(z[:,1]+.5*u*(z[:,2]-z[:,0])+ .5*u*u*(z[:,2]+z[:,0]-2*z[:,1]))
  loc=interp(t+eps*incident(t,r,w,12000))
  mid=interp(t+.5*(shift(t+s)+shift(t-s)))
  obs=(a[:,i,138:263]-1)@proj
  y=obs[idx]
  ref=base[idx,1]
  assert np.max(abs(interp(t)[:,1]-ref))<1e-11
  row=rows[i]
  valid=bool(row['pre']<1e-8 and row['core'] and row['far'] and row['retention']>=.5 and row['charge']<.001 and (i>2 or row['energy']<=1e-5))
  plans=[loc[:,1],spatial(loc),spatial(mid)]
  late=(rms(obs[30000:38353]-base[30000:38353,1])/rms(base[30000:38353,1])).tolist()
  joint=float(np.linalg.norm(obs[30000:38353]-base[30000:38353,1])/np.linalg.norm(base[30000:38353,1]))
  assert abs(joint-row['sensorErr'][1])<1e-8
  out.append(dict(i=i,valid=valid,offset=float(abs(offset).max()),signal=rms(y-ref).tolist(),late=late,full=[(rms(z-y)/rms(y-ref)).tolist() for z in plans],amp=[(rms(abs(z)-abs(y))/rms(abs(y)-abs(ref))).tolist() for z in plans]))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
