from pathlib import Path
s=Path('../../round1640/periodic/remote.py').read_text()
r=Path('../../round1637/width/analyze.py').read_text()
a=r[r.index('def incident'):r.index('from functools')].replace('np.sqrt(.95)/1.75','np.sqrt(.95/4)')
b=s[s.index('  p=np.unwrap'):s.index('   X,Y=age')].replace('  from scipy.optimize import linprog','')
Path('remote.py').write_text(s[:s.index('def sample')]+a+'''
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
'''+b+'''   return age[2400:]-age[2400],bool(valid and forward)
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(19201,5,388))
 rows=json.loads(Path(name).read_text())['rows']
 h=float(name.split('_')[1]);out=[]
 T=np.arange(16785)*.5
 for site,radius in [('core',h),('sensor',10.)]:
  F,G=[incident(T+1204,radius,width,2000,null) for null in (False,True)]
  paths=[];scores=[];late=2792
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
   scores.append(dict(valid=valid,raw=worst(age,T),incident=worst(age,tau),late=worst(age[late:],T[late:])))
  z,p,m,q,n=paths
  def stats(a,b):
   def comp(y):return [float(np.sqrt(np.mean(y*y))),float(abs(y).max()),*y[-1].tolist()]
   return dict(F=comp(a),G=comp(b),ratio=float(np.linalg.norm(b)/np.linalg.norm(a)))
  out.append(dict(site=site,width=width,valid=all(s['valid'] for s in scores),scores=scores,odd=stats((p-m)/2,(q-n)/2),even=stats((p+m)/2-z,(q+n)/2-z)))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
''')
