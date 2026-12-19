maps={('core', 1): [998633.0870062289, 998433.242951378], ('core', 3): [998646.9027745547, -33.88184830497048, 21.32190812453056, 998424.4690895244, -14.141414390153185, 37.07362648236411], ('core', 5): [998692.7601230018, 27.333833787086025, 7.328413506956464, 21.261281664029656, -7.450167212062827, 998464.1673529635, 12.378761524640314, 23.30133979365809, 11.000242213451891, -5.379595197383098], ('sensor', 1): [998707.3628030476, 998722.3912072559], ('sensor', 3): [998708.7659626547, 27.013240337203424, 2.676631309670858, 998723.2532745117, 87.3350458894218, -176.237065117686], ('sensor', 5): [998664.2950385151, 5.313856584342067, 16.481412751734396, 44.99581020785912, -16.328456621428177, 998457.249952568, -18.336783965693023, 20.308891823282984, 27.842806392117488, -9.931713178730224]}
periods={'core': [1130, 874], 'sensor': [1130, 1130]}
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
def clock(site,z,row):
  p=np.unwrap(np.angle(z),axis=0)
  valid=row['core'] and row['retention']>=.5 and row['charge']<.001 and row['energy']<=1e-5 and (site=='core' or row['far'])
  t=4+1200*(p-p[0])/[480.413,416.719]
  from scipy.optimize import linprog
  T=np.arange(len(p)-2400)*.5
  lag=2400
  for degree in (5,):
   angle=2*np.pi*t/periods[site]
   basis=np.stack([9600*((t-9600)/9600)**k for k in range(1,4)]+[9600*np.sin(angle),9600*np.cos(angle)],axis=2)[:,:,:degree]
   age=(basis*np.array(maps[site,degree]).reshape(2,degree)).sum(2)*1e-6
   forward=bool(np.diff(age,axis=0).min()>0)
   return age[2400:]-age[2400],bool(valid and forward)
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(38401,5,388))
 rows=json.loads(Path(name).read_text())['rows']
 h=float(name.split('_')[1]);out=[]
 T=np.arange(35985)*.5
 for site,radius in [('core',h),('sensor',10.)]:
  F,G=[incident(T+1204,radius,576,12000,null) for null in (False,True)]
  paths=[];scores=[];late=22792
  for i,shift in enumerate([0*F,.02*F,-.02*F,.02*G,-.02*G]):
   u=a[:,i]
   q=u[:,5:9:2]+1j*u[:,6:9:2]
   v=u[:,9:13:2]+1j*u[:,10:13:2]
   r=(u[:,13:].reshape(-1,3,125)[:,1]-1)@proj
   z=(q-1j*v/mass)[8:-8] if site=='core' else r[8:-8]-1j*velocity(r)/mass
   age,valid=clock(site,z,rows[i])
   tau=T+shift
   assert abs(shift[0])<1e-10 and abs(shift[late:]).max()<1e-10
   paths.append((age-tau[:,None])[late:])
   scores.append(dict(valid=valid and rows[i]['pre']<1e-8,pre=rows[i]['pre'],short=worst(age,tau,1200),raw=worst(age,T),incident=worst(age,tau),late=worst(age[late:],T[late:])))
  z,p,m,q,n=paths
  def stats(a,b):
   def comp(y):return [float(np.sqrt(np.mean(y*y))),float(abs(y).max()),*y[-1].tolist()]
   return dict(F=comp(a),G=comp(b),ratio=float(np.linalg.norm(b)/np.linalg.norm(a)))
  out.append(dict(peak=max(float(abs(y-z).max()) for y in paths),site=site,width=576,valid=all(s['valid'] for s in scores),scores=scores,odd=stats((p-m)/2,(q-n)/2),even=stats((p+m)/2-z,(q+n)/2-z)))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
