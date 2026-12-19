coeff={('core', 2): [[0.33612437793740096, 6.18933515095597], [0.33325033873009136, -319.65286916415215]], ('core', 4): [[0.147860615666209, 6.076652799726085, 0.004717208400485438, 0.02805680996959095], [0.047041065751259756, 36.20718809288905, 0.0007995675928731789, 0.44752045743873287]], ('sensor', 2): [[-0.08123867315658471, 130.179911561458], [1.0319117307940977, -271.08757975395196]], ('sensor', 4): [[0.030674214890394222, 35.07064094954099, 0.015883734137123365, 0.04151869493457613], [-0.0399768981557126, 13.92780082130437, 0.005032876939531602, 0.6276331807863936]]}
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
  pre=slice(0,2352)
  def offset(z,template):
   return np.array([(z[pre,k]-np.interp(phase[pre,k],P[:,k],template[:,k])).mean() for k in range(2)])
  d-=offset(A,U)
  b-=offset(B,V)
  def integral(a):
   return np.vstack([np.zeros(2),np.cumsum(.5*(a[1:]+a[:-1])*np.diff(Y,axis=0),axis=0)])
  f=np.stack([d,b,integral(d),integral(b)],axis=2)
  t=T+[0,.02,-.02,.02,-.02][i]*incident(T,h if site=='core' else 10.,576,12000,i>2)
  if run!=1676:
   radius=h if site=='core' else 10.
   center=([13695,14260] if run!=1710 else [13412.5,13977.5])[int(i>2)]
   wave=incident(T,radius,576,center)
   if run!=1707:wave=incident(T,radius,576,12000)-wave
   t=T+[0,.02,-.02,.02,-.02][i]*wave
  valid=row['pre']<1e-8 and row['core'] and row['retention']>=.5 and row['charge']<.001 and row['energy']<=1e-5 and (site=='core' or row['far'])
  ok=bool(valid and np.diff(x,axis=0).min()>0 and (x[-1]<=P[-1]).all() and (x[0]>=P[0]).all())
  traces.append((Y,f,t,ok))
 return traces
run=int(Path.cwd().name[2:])
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(38401,5,388))
 rows=json.loads(Path(name).read_text())['rows']
 h=float(name.split('_')[1]);out=[]
 for site in ['core','sensor']:
  data=features(a,rows,site,h,5)
  for n in [0,2,4]:
   c=np.array(coeff[site,n]) if n else np.zeros((2,0))
   for i,(y,f,t,ok) in enumerate(data):
    obs=y+(f[:,:,:n]*c).sum(2)
    out.append(dict(site=site,n=n,i=i,valid=ok,forward=bool(np.diff(obs,axis=0).min()>0),short=worst(obs,t,1200),long=worst(obs,t),late=worst(obs[27392:],T[27392:],1200)))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
