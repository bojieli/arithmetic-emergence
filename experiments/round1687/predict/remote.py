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
 v[ix]=width**2*(hi[ix]-lo[ix])*c/(4*r)*(((1-u*u)**6*(0.2759827722589696*(1-34*u*u+323/3*u**4) if null==2 else (.47915742374995507*(1-15*u*u) if null else 1)))@w)/(12/np.sqrt(11)*(10/11)**5)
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
width=576
def evaluate(name,amp,new):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(19201,5,388))
 rows=json.loads(Path(name).read_text())['rows']
 h=float(Path(name).name.split('_')[1]);out=[]
 T=np.arange(16785)*.5
 for site,radius in [('core',h),('sensor',10.)]:
  if new==2:F,G=[k*incident(T+1204,radius,width,2000,2) for k in (1,10)]
  elif new:F,G=[incident(T+1204,radius,width*np.sqrt(t),2000,False) for t in (2/3,14/15)]
  else:F,G=[incident(T+1204,radius,width,2000,null) for null in (False,True)]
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

def sample(name):
 def control(f):return np.memmap(Path(f).with_suffix('.raw'),dtype='<f8',mode='r',shape=(19201,5,388))[:,0]
 refs=[]
 for run,new in [(1652,0),(1673,1)]:
  f=Path('../ae'+str(run))/name
  digest,data=evaluate(str(f),.002,new)
  assert digest==json.loads(f.read_text())['sha256'] and np.array_equal(control(name),control(f))
  refs.append(data)
 digest,data=evaluate(name,.002,2)
 t=np.array([2/3,14/15])
 weights=np.array([7/32,25/32])*(34-646/3+8*323/3*(1-t))/np.sqrt(t)
 out=[]
 for a,b,c in zip(*refs,data):
  assert a['site']==b['site']==c['site']
  guess=.2759827722589696*((1-34+323/3)*a['traces'][0]+weights[0]*b['traces'][0]+weights[1]*b['traces'][1])
  def miss(x,y):return float(np.linalg.norm(x-y)/np.linalg.norm(y))
  for i,y in enumerate(c['traces'][:2]):
   x=guess*10**i
   gates=[c['scores'][j] for j in (0,1+2*i,2+2*i)]
   out.append(dict(site=c['site'],amp=.002*10**i,valid=all(r['valid'] for r in a['scores'][:3]+b['scores']+gates),error=miss(x,y),first=miss(x[:,0],y[:,0]),second=miss(x[:,1],y[:,1]),direct=miss(10*c['traces'][0],y) if i else None,ppm=max(max(r['incident']) for r in gates),rms=float(np.sqrt(np.mean(y*y)))))
 return digest,out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
