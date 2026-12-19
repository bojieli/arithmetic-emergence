import numpy as np
def longest(e,t):
 best=(0,0,0,0.)
 for sign in [-1,1]:
  u=sign*e-.0005*t
  z=np.minimum.accumulate(u)
  i=np.searchsorted(-z,-u,side='right')
  spans=np.arange(len(u))-i
  j=int(spans.argmax())
  if spans[j]>0:
   k=int(i[j])
   best=max(best,(j-k,k,j,float(1e6*(e[j]-e[k])/(t[j]-t[k]))))
  lag=max(1,int(spans[j])+1)
  if lag<len(u):assert np.all(u[lag:]<=z[:-lag])
 return best
coeff={('core', '144'): [[1.58497295003092, -3.548054168857039, 0.011023430456537383, 0.04902883491048718, -0.020510879722903403, 0.051833890192565256], [1.6601756410361443, -1.2377611821488552, 0.006891967831538704, 0.3857200231435905, -0.020620552012734817, -0.31026337692420874]], ('core', '300'): [[1.6301945906196982, -6.5429040810679515, 0.01182267840590344, 0.04025427508517332, -0.022781090231696183, 0.08934744252783262], [1.6815953894716935, -30.684502029275613, 0.007096704871953061, -0.3904261126821917, -0.021243991354176893, 2.0]], ('core', 'cap'): [[1.140476360114772, -4.8390600459286945, 0.010881856244271869, -0.0012366211558950898, -0.01864772341937543, 0.18577405780506415], [1.622541543254232, -14.407684843952557, 0.006825824437629174, -0.022641926552801388, -0.020860104139088186, 1.301123989575026]], ('sensor', '144'): [[1.4475777545343147, 0.7128072961795408, 0.02082035163812571, 0.028448921170947026, -0.025868665633344223, 0.38852612278210513], [0.8810942019682522, -17.29872324562318, 0.0066267340275481335, 0.2256970686187034, -0.013738485392016372, 0.4188174555982413]], ('sensor', '300'): [[1.7976300318973768, 1.731634230866804, 0.02201280836196144, 0.027431210805607082, -0.029012326569501454, 0.3253872380321572], [1.238916806174061, 14.892844851232574, 0.007967118974635964, 0.6594762557283226, -0.017430717439134998, -1.0013054303855555]], ('sensor', 'cap'): [[1.7143416521361885, -0.9906990900769975, 0.02053808579926681, -0.01823013739969156, -0.025417035011721396, 0.5858351405417961], [1.4537616617253077, -32.050329347855985, 0.00881996210676893, -0.31341588315157354, -0.020260436787882183, 2.0]]}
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
T=np.arange(35945)*.5+1204
knots=np.arange(0,19651,75)
def worst(age,t,lag=2400):
 x,y=age.T
 assert np.diff(t).min()>0
 out=[]
 for e in (x-t,y-t,x-y):
  rate=0.
  for sign in (-1,1):
   v=sign*e*1e6
   for _ in range(40):
    f=v-rate*t
    g=f[lag:]-np.minimum.accumulate(f[:-lag])
    if g.max()<1e-5:break
    j=int(g.argmax())+lag
    i=int(f[:j-lag+1].argmin())
    rate=float((v[j]-v[i])/(t[j]-t[i]))
   else:raise AssertionError()
  out.append(rate)
 return out
def features(a,rows,site,h,count):
 traces=[]
 for i in range(count):
  u=a[:,i];row=rows[i]
  q=u[:,5:9:2]+1j*u[:,6:9:2]
  v=u[:,9:13:2]+1j*u[:,10:13:2]
  r=(u[:,13:].reshape(-1,3,125)[:,1]-1)@proj
  X,W=(q[8:-8],-1j*v[8:-8]/mass) if site=='core' else (r[8:-8],-1j*velocity(r)/mass)
  z=X+W
  p=np.unwrap(np.angle(z),axis=0)
  def avg(y):
   s=np.vstack((np.zeros(2),np.cumsum(y,axis=0)))
   return (s[49:]-s[:-49])/49
  phase=avg(p-p[0])
  power=abs(z)**2+abs(X-W)**2
  A=avg(np.log(power))
  B=avg(abs(X-W)**2/power)
  if i==0:
   path=Path('/dev/shm/ae1722/f8e094533357be05f4d6ad9c5ea54cb3fdea80b79ba535b75bd8d947f08f9538')
   assert hashlib.sha256(path.read_bytes()).hexdigest()==path.name
   P,U,V=np.memmap(path,dtype='<f8',shape=(2,3,38337,2),mode='r')[int(site=='sensor')]
   assert np.diff(P,axis=0).min()>0
  j=slice(2376,-16)
  x=phase[j]
  def lookup(y):return np.column_stack([np.interp(x[:,k],P[:,k],y[:,k]) for k in range(2)])
  Y=lookup(np.broadcast_to((16+.5*np.arange(len(P)))[:,None],P.shape))
  assert len(Y)==len(T)
  d=A[j]-lookup(U);b=B[j]-lookup(V)
  def integral(a):
   return np.vstack([np.zeros(2),np.cumsum(.5*(a[1:]+a[:-1])*np.diff(Y,axis=0),axis=0)])
  f=np.stack([d,b,integral(d),integral(b)],axis=2)
  t=T+[0,.02,-.02,.02,-.02][i]*incident(T,h if site=='core' else 10.,576,12000,i>2)
  if run!=1676:
   radius=h if site=='core' else 10.
   center=([13695,14260] if run!=1710 else [13412.5,13977.5])[int(i>2)]
   if run==1726:center=[6350,6915][int(i>2)]
   wave=incident(T,radius,576,center)
   if run not in (1707,1726):wave=incident(T,radius,576,12000)-wave
   if run==1730:
    wave=incident(T,radius,576,12000)
    if i>2:wave-=incident(T,radius,576,13695)
   t=T+[0,.02,-.02,.02,-.02][i]*wave
  if run==1734:
   wave=incident(T,radius,576,12000)-incident(T,radius,576,14118.75 if i>2 else 13553.75)
   t=T+[0,.02,-.02,.02,-.02][i]*wave
  if run==1751:
   def pair(c):return incident(T,radius,576,c)-incident(T,radius,576,c+1695)
   t=T+[0,.02,-.02,.02,-.02][i]*(pair(12000)+(1 if i<3 else -1)*pair(15390))
  valid=(run!=1751 or row['overlap']<1e-8) and row['pre']<1e-8 and row['core'] and row['retention']>=.5 and row['charge']<.001 and row['energy']<=1e-5 and (site=='core' or row['far'])
  ok=bool(valid and np.diff(x,axis=0).min()>0 and (x[-1]<=P[-1]).all() and (x[0]>=P[0]).all())
  terms=[f]
  for tau in [144]:
   p=np.exp((Y-Y[:1])/tau)
   terms.extend([(integral(p*a)/p)[:,:,None] for a in (d,b)])
  f=np.concatenate(terms,axis=2)
  traces.append((Y,f,t,ok))
 return traces
run=int(Path.cwd().name[2:])
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(38401,5,388))
 rows=json.loads(Path(name).read_text())['rows']
 h=float(name.split('_')[1]);out=[]
 for site in ['core','sensor']:
  data=features(a,rows,site,h,5)
  for n in ["144","300","cap"]:
   c=np.array(coeff[site,n]) if n else np.zeros((2,0))
   for i,(y,f,t,ok) in enumerate(data):
    obs=y+(f*c).sum(2)
    e=obs-t[:,None]
    e-=e[:1].copy()
    peak=float(max(abs(e).max(),abs(e[:,0]-e[:,1]).max()))
    rates=[worst(obs,t,lag) for lag in (1,48,288,600,1200)]
    spans=[longest(v,t) for v in (e[:,0],e[:,1],e[:,0]-e[:,1])]
    for lag,r in zip((1,48,288,600,1200),rates):
     for value,w in zip(r,spans):
      assert abs(value-500)<1e-5 or (value>500)==(w[0]>=lag)
    out.append(dict(model=n,peak=peak,site=site,i=i,valid=ok,forward=bool(np.diff(obs,axis=0).min()>0),rates=rates,spans=spans))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
