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
  radius=h if site=='core' else 10.
  t=T+[0,.02,.02,.02,.02][i]*incident(T,radius,widths[int(i>2)],12000)
  assert abs(t[T>=16000]-T[T>=16000]).max()<1e-9
  valid=row['overlap']<1e-8 and row['pre']<1e-8 and row['core'] and row['retention']>=.5 and row['charge']<.001 and (i>0 or row['energy']<=1e-5) and (site=='core' or row['far'])
  ok=bool(valid and np.diff(x,axis=0).min()>0 and (x[-1]<=P[-1]).all() and (x[0]>=P[0]).all())
  terms=[f]
  for tau in [144]:
   p=np.exp((Y-Y[:1])/tau)
   terms.extend([(integral(p*a)/p)[:,:,None] for a in (d,b)])
  f=np.concatenate(terms,axis=2)
  traces.append((Y,f,t,ok))
 return traces
run=int(Path.cwd().name[2:])
def maximum(e,t,lag=1200):
 r=0.;w=(0.,0,1200)
 for s in (1,-1):
  v=e*(s*1e6)
  for _ in range(40):
   u=v-r*t
   z=u[lag:]-np.minimum.accumulate(u[:-lag])
   j=int(z.argmax())+lag
   if z[j-lag]<1e-5:break
   i=int(u[:j-lag+1].argmin())
   r=float((v[j]-v[i])/(t[j]-t[i]))
   w=(r,i,j)
  else:raise AssertionError()
 return w
widths=[576,576]
def sample(name):
 h=float(name.split('_')[1])
 data=[]
 for path in [Path('../ae1771')/name,Path(name)]:
  a=np.memmap(path.with_suffix('.raw'),dtype='<f8',mode='r',shape=(38401,5,388))
  d=json.loads(path.read_text())
  digest=hashlib.sha256(a).hexdigest()
  assert digest==d['sha256']
  data.append((a,d['rows'],digest))
 ref,trial=data
 valid=all(r['energy']<=1e-5 and r['replay']<1e-8 for r in ref[1][:3]) and trial[1][0]['replay']<1e-8
 out=[]
 for site in ('core','sensor'):
  def gaps(item):
   g=features(item[0],item[1],site,h,5)
   return [(y[:,0]-y[:,1],bool(ok and np.diff(y,axis=0).min()>0)) for y,_,_,ok in g]
  a,b=gaps(ref),gaps(trial)
  assert np.max(abs(a[0][0]-b[0][0]))<1e-8
  for j,coef in enumerate([2,.5,-.5,-1],1):
   for stage,mask in [('pulse',abs(T-12000)<=576),('late',T>=15000)]:
    x=(a[1][0]-a[3][0])[mask]
    y=(b[j][0]-a[3][0])[mask]
    def stats(x,y):
     return [float(x@y/(x@x)),float(np.linalg.norm(y-coef*x)/np.linalg.norm(coef*x)),float(abs(x).max()),float(abs(y).max())]
    ok=valid and all(r[1] for r in [a[0],a[1],a[3],b[0],b[j]])
    out.append(dict(site=site,stage=stage,arm=j,coef=coef,valid=bool(ok),elapsed=stats(x,y),rate=stats((x[1200:]-x[:-1200])*1e6/600,(y[1200:]-y[:-1200])*1e6/600),ref=ref[2]))
 return digest,out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
