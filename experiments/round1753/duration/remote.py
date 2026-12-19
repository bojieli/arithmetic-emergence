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
coeff={('core', 4): [[-0.7928937573124935, -0.6146694095645081, 0.010642301050866066, 0.00669201714571124], [-0.3314773993603485, 50.028248629006356, 0.00644553556599099, 0.13248136089109003]], ('core', 6): [[1.4401211795045283, -0.597299127059392, 0.010718207848452005, -0.0028492777149051883, -0.02283474294729488, 0.183150099618812], [1.455392232107545, 43.549087208592475, 0.006464294219659084, 0.2948667078413787, -0.01950685214257995, 0.2934127249829917]], ('core', 10): [[-0.22239783901551935, -0.3883952357756221, -0.002102693164595937, -0.5326307476899722, 0.005625164244560127, 0.21646747535441171, -0.025628808295912478, -0.9242296608768348, 0.02799946602766979, 1.318613109340145], [0.8330082165773728, 6.792978928546872, 0.004061735827649986, -0.5417827923926082, -0.009893936565199497, 0.48377306700802847, -0.008842384537608505, -0.36152995509798685, 0.006904840146762346, 1.0306413605057432]], ('sensor', 4): [[0.5353940956845209, 3.9852901269915044, 0.019201651005805453, 0.003981686829191015], [-0.10950472147830893, 32.26396815858833, 0.008577339454369606, -0.09822094969753606]], ('sensor', 6): [[1.022919149468127, 3.639516252219138, 0.020105820038182492, -0.032941246162891964, -0.020693632388086743, 0.892285763081398], [1.6904224729663568, -53.7759868543314, 0.009058485371763713, 0.12264446106335523, -0.020738986318918774, 0.8424400261244609]], ('sensor', 10): [[-0.7310944437963004, 0.1435461746684847, 0.005678820173704621, -0.4415998521062739, 0.016628497984155593, 0.9851734702344748, -0.031787942398484315, -0.9067444031350983, 0.031211867000429442, 1.0982033213996905], [0.5858966698798667, -2.681215099245529, 0.009280952287182757, 0.3108974192695995, -0.001817452903408413, -0.32455833389492095, -0.010801663860975239, 1.6751594000101742, 0.0027834925440215273, -1.417731921239022]]}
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
  for n in [6]:
   c=np.array(coeff[site,n]) if n else np.zeros((2,0))
   for i,(y,f,t,ok) in enumerate(data):
    obs=y+(f[:,:,:n]*c).sum(2)
    e=obs-t[:,None]
    e-=e[:1].copy()
    peak=float(max(abs(e).max(),abs(e[:,0]-e[:,1]).max()))
    rates=[worst(obs,t,lag) for lag in (1,48,288,600,1200)]
    spans=[longest(v,t) for v in (e[:,0],e[:,1],e[:,0]-e[:,1])]
    for lag,r in zip((1,48,288,600,1200),rates):
     for value,w in zip(r,spans):
      assert abs(value-500)<1e-5 or (value>500)==(w[0]>=lag)
    out.append(dict(peak=peak,site=site,i=i,valid=ok,forward=bool(np.diff(obs,axis=0).min()>0),rates=rates,spans=spans))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
