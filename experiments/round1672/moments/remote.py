maps={'core': [999874.4141246886, 163.34188792471485, -10.153952073825344, 37.76473616967057, -18.284531887044984, 999732.823969675, -176.85686003234466, 143.22565574202295, 22.296477246867795, -3.319592918518478], 'sensor': [999918.8734669365, 152.84942740726208, -32.58265131240153, 82.45217597138348, -31.66812892176802, 999778.0940045485, -167.0883216311845, 111.53467658458439, 56.599879965368345, -16.715286065605046]}
periods={'core': [1083, 840], 'sensor': [1083, 1083]}
from pathlib import Path
exec(Path('analyze.py').read_text().split('def stats(')[0])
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

def worst(age,t):
 lag=2400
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
def clock(site,z,row):
  p=np.unwrap(np.angle(z),axis=0)
  delta=p[4800:]-p[2400:-2400]
  assert delta.min()>0
  valid=row['core'] and row['retention']>=.5 and row['charge']<.001 and row['energy']<=1e-5 and (site=='core' or row['far'])
  t=4+1200*(p-p[0])/[480.413,416.719]

  T=np.arange(len(p)-2400)*.5
  lag=2400
  for degree in (5,):
   angle=2*np.pi*t/periods[site]
   basis=np.stack([4800*((t-4800)/4800)**k for k in range(1,4)]+[4800*np.sin(angle),4800*np.cos(angle)],axis=2)
   age=(basis*np.array(maps[site]).reshape(2,degree)).sum(2)*1e-6
   forward=bool(np.diff(age,axis=0).min()>0)
   return age[2400:]-age[2400],bool(valid and forward)
def evaluate(name,amp):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(19201,5,388))
 rows=json.loads(Path(name).read_text())['rows']
 h=float(Path(name).name.split('_')[1]);out=[]
 T=np.arange(16785)*.5
 for site,radius in [('core',h),('sensor',10.)]:
  F,G=[incident(T+1204,radius,width,2000,null) for null in (False,True)]
  paths=[];scores=[];late=2792
  for i,shift in enumerate([0*F,amp*F,-amp*F,amp*G,-amp*G]):
   u=a[:,i]
   q=u[:,5:9:2]+1j*u[:,6:9:2]
   v=u[:,9:13:2]+1j*u[:,10:13:2]
   r=(u[:,13:].reshape(-1,3,125)[:,1]-1)@proj
   z=(q-1j*v/mass)[8:-8] if site=='core' else r[8:-8]-1j*velocity(r)/mass
   age,valid=clock(site,z,rows[i])
   tau=T+shift
   assert abs(shift[0])<1e-10 and abs(shift[late:]).max()<1e-10
   paths.append((age-tau[:,None])[late:])
   scores.append(dict(valid=valid,raw=worst(age,T),incident=worst(age,tau),late=worst(age[late:],T[late:])))
  z,p,m,q,n=paths
  def stats(a,b):
   def comp(y):return [float(np.sqrt(np.mean(y*y))),float(abs(y).max()),*y[-1].tolist()]
   return dict(F=comp(a),G=comp(b),ratio=float(np.linalg.norm(b)/np.linalg.norm(a)))
  out.append(dict(traces=[(p-m)/2,(q-n)/2,(p+m)/2-z,(q+n)/2-z],site=site,width=width,valid=all(s['valid'] for s in scores),scores=scores,odd=stats((p-m)/2,(q-n)/2),even=stats((p+m)/2-z,(q+n)/2-z)))
 return hashlib.sha256(a).hexdigest(),out

def weights(n):
 k=np.arange(1,2*n,2)
 N=.47915742374995507
 b=N*(1-15*k/(k+14))
 M=(.5**np.arange(n)[None,:])**(k[:,None]+1)
 x,w=np.polynomial.legendre.leggauss(32)
 F=(1-x*x)**6;P=-12*x*(1-x*x)**5
 Q=N*((1-15*x*x)*P-30*x*F)
 V=x[None,:]**k[:,None]
 assert abs((V@(Q*w))/(V@(P*w))-b).max()<1e-11
 c=np.linalg.solve(M,b)
 assert abs(M@c-b).max()<1e-10
 return c
def sample(name):
 global width
 out=[];records=[]
 for i,run in enumerate([1652,1651,1670,1671][:count]):
  width=576//2**i
  f=Path('../ae'+str(run))/name
  digest,rows=evaluate(str(f),.002)
  assert digest==json.loads(f.read_text())['sha256']
  control=np.memmap(f.with_suffix('.raw'),dtype='<f8',mode='r',shape=(19201,5,388))[:,0]
  if i==0:base=control
  else:assert np.array_equal(control,base)
  records.append(rows)
 for site in range(2):
  g=[r[site] for r in records]
  for i in range(count-1):
   n=count-i
   c=weights(n)
   truth=g[i]['traces'][1]
   pred=sum(w*r['traces'][0] for w,r in zip(c,g[i:]))
   def miss(x,y):return float(np.linalg.norm(x-y)/np.linalg.norm(y))
   wide,narrow=g[i],g[i+1]
   out.append(dict(site=wide['site'],width=wide['width'],n=n,valid=all(r['valid'] for r in g[i:]),coeff=c.tolist(),odd=wide['odd'],even=wide['even'],narrowOdd=narrow['odd'],narrowEven=narrow['even'],scores=wide['scores'],narrowScores=narrow['scores'],relative=narrow['odd']['ratio']/wide['odd']['ratio'],error=miss(pred,truth),first=miss(pred[:,0],truth[:,0]),second=miss(pred[:,1],truth[:,1]),projection=float((pred*truth).sum()/(truth*truth).sum())))
 return digest,out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
