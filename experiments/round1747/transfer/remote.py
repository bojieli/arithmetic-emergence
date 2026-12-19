coeff={('core', 0): [[0.8888626714190072, -2.782357588489381, 0.009840100577152322, 0.0027439414018325336, -0.01238874851808666, 0.08783364081467404], [1.2793340190427023, 1.2875731671916284, 0.00624748613602822, -0.5549581764776461, -0.014439833045089234, 1.5978881591794485]], ('core', 1130): [[2.256722299568514, -4.579878628265607, 0.009963669115083647, -0.008562826047725755, -0.033665589009110465, 0.3333474656727054, 0.0010871332312261208, -0.11279274598887007, 0.0029990824451371157, 0.017099029565153974], [1.8294947946026445, 2.3688447206220062, 0.006314119390540875, -0.9478855356306355, -0.019831017180679998, 1.3751030289566057, -0.00013476286407254143, -0.4231451283589007, 0.0006592390697456793, 0.5262683402492869]], ('core', 4520): [[1.764911237644804, -4.435093472258859, 0.0098979874115448, -0.009900402161621387, -0.026466054327341653, 0.3465352717192276, 0.00027475401816137013, -0.0912610199902855, 0.000787780137792726, 0.040470611521285026], [1.7557057363454085, 1.2804511704768224, 0.006376410337093082, -0.9288733464422828, -0.022852576605919852, 1.1757107327884053, 4.7529643488193915e-05, 0.0013713483687948062, 0.0003837438475147692, -0.05310038186006509]], ('sensor', 0): [[0.676210543038972, 2.0245993661552415, 0.01880461384257261, -0.004728268938364969, -0.005208926019204209, 0.2687767087955257], [1.2908579899339807, -9.16579322081387, 0.009155020402146809, -0.3904670161712826, -0.014200796663270369, 1.4212686014148557]], ('sensor', 1130): [[4.560112638928633, -2.635789506972871, 0.01860118582192013, -0.03381956794876375, -0.05070184532792363, 0.9807534212165021, 0.00015904530059517608, -0.39303533087187187, 0.010178308592595895, 0.09818991724187759], [3.767596338323468, -14.053533215261632, 0.00910172123675225, -0.31669927606952747, -0.03137150011504952, 0.624331827052641, -0.0021609343770942696, -0.30362118375959385, 0.003362342809084386, 0.3967103551363099]], ('sensor', 4520): [[4.702112001695622, 1.4057013039004247, 0.01908119004417982, -0.018431041447583226, -0.054390003653448475, 0.4906668467242352, 0.0001275867278729865, -0.2103046058238244, 0.003936025516433966, 0.08500251604496901], [2.581075192902283, -12.677154039329523, 0.009190524515742577, -0.3602480384735737, -0.0274855497785159, 0.14396854882232898, -0.00013512814449504916, -0.11549838759916131, 0.0008517597253081279, 0.2160839439991063]]}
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
  valid=row['pre']<1e-8 and row['core'] and row['retention']>=.5 and row['charge']<.001 and row['energy']<=1e-5 and (site=='core' or row['far'])
  ok=bool(valid and np.diff(x,axis=0).min()>0 and (x[-1]<=P[-1]).all() and (x[0]>=P[0]).all())
  terms=[f]
  for tau in [144]:
   p=np.exp((Y-Y[:1])/tau)
   terms.extend([(integral(p*a)/p)[:,:,None] for a in (d,b)])
  f=np.concatenate(terms,axis=2)
  bank={0:f}
  for damp in (1130,4520):
   p=np.exp((Y-Y[:1])*(1/damp-2j*np.pi/1130))
   z=np.stack([integral(p*a)/p for a in (d,b)],axis=2)
   bank[damp]=np.concatenate([f,z.real,z.imag],axis=2)
  f=bank
  traces.append((Y,f,t,ok))
 return traces
run=int(Path.cwd().name[2:])
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(38401,5,388))
 rows=json.loads(Path(name).read_text())['rows']
 h=float(name.split('_')[1]);out=[]
 for site in ['core','sensor']:
  data=features(a,rows,site,h,5)
  for n in [0,1130,4520]:
   c=np.array(coeff[site,n])
   for i,(y,f,t,ok) in enumerate(data):
    obs=y+(f[n]*c).sum(2)
    e=obs-t[:,None]
    e-=e[:1].copy()
    peak=float(max(abs(e).max(),abs(e[:,0]-e[:,1]).max()))
    out.append(dict(peak=peak,site=site,n=n,i=i,valid=ok,forward=bool(np.diff(obs,axis=0).min()>0),short=worst(obs,t,1200),long=worst(obs,t),late=worst(obs[27392:],T[27392:],1200)))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
