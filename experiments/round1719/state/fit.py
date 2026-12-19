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
   P,U,V=phase,A,B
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
  valid=row['pre']<1e-8 and row['core'] and row['retention']>=.5 and row['charge']<.001 and row['energy']<=1e-5 and (site=='core' or row['far'])
  ok=bool(valid and np.diff(x,axis=0).min()>0 and (x[-1]<=P[-1]).all() and (x[0]>=P[0]).all())
  traces.append((Y,f,t,ok))
 return traces
from scipy.optimize import linprog
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(38401,5,388))
 rows=json.loads(Path(name).read_text())['rows']
 h=float(name.split('_')[1]);out=[]
 for site in ['core','sensor']:
  data=features(a,rows,site,h,3)
  assert all(r[-1] for r in data)
  for n in (2,4):
   c=np.zeros((2,n));E=0;constraints=[];lag=1200
   for step in range(100):
    added=0;excess=0.
    for y,F,t,_ in data:
     f=F[:,:,:n]
     X,Y=(y+(f*c).sum(2)).T
     for mode,e in enumerate([X-t,Y-t,X-Y]):
      for sign in [1,-1]:
       v=sign*e-E*t*1e-6
       g=v[lag:]-np.minimum.accumulate(v[:-lag])
       excess=max(excess,float(g.max()))
       for start in range(0,len(g),1800):
        j=start+int(g[start:start+1800].argmax())+lag
        if g[j-lag]<2e-6:continue
        i=int(v[:j-lag+1].argmin())
        dt=t[j]-t[i]
        w=np.array([[1,0],[0,1],[1,-1]][mode])*sign*1e6/dt
        constraints.append(np.r_[(w[:,None]*(f[j]-f[i])).ravel(),-1,-w@(y[j]-y[i]-dt)])
        added+=1
    if not added:break
    M=np.array(constraints)
    result=linprog(np.r_[np.zeros(n*2),1],A_ub=M[:,:-1],b_ub=M[:,-1],bounds=([(-1000,1000)]*2+[(-2,2)]*2)[:n]*2+[(0,None)],method='highs')
    assert result.success,result.message
    E=float(result.fun);c=result.x[:-1].reshape(2,n)
   else:raise AssertionError()
   out.append(dict(site=site,n=n,E=E,max=E+excess*1e6/580,steps=step,c=c.tolist()))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
