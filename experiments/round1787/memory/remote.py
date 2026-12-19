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
  t=T+[0,.02,-.02,.02,-.02][i]*incident(T,radius,widths[int(i>2)],12000)
  assert abs(t[T>=16000]-T[T>=16000]).max()<1e-9
  valid=row['overlap']<1e-8 and row['pre']<1e-8 and row['core'] and row['retention']>=.5 and row['charge']<.001 and row['energy']<=1e-5 and (site=='core' or row['far'])
  ok=bool(valid and np.diff(x,axis=0).min()>0 and (x[-1]<=P[-1]).all() and (x[0]>=P[0]).all())
  terms=[f]
  for tau in [144]:
   p=np.exp((Y-Y[:1])/tau)
   terms.extend([(integral(p*a)/p)[:,:,None] for a in (d,b)])
  f=np.concatenate(terms,axis=2)
  traces.append((Y,f,t,ok))
 return traces
run=int(Path.cwd().name[2:])
widths=[576,2304] if run in (1767,1768) else [1152,3456]
def sample(name):
 global widths
 h=float(name.split('_')[1]);out=[]
 data={};checks=[]
 for n,widths in [(run-7,[576,2304]),(run,[1152,3456])]:
  path=Path('../ae'+str(n))/name
  a=np.memmap(path.with_suffix('.raw'),dtype='<f8',mode='r',shape=(38401,5,388))
  d=json.loads(path.read_text())
  digest=hashlib.sha256(a).hexdigest()
  assert digest==d['sha256'];checks.append(digest)
  for site in ['core','sensor']:
   g=features(a,d['rows'],site,h,5)
   for i,w in zip([1,3],widths):
    valid=all(g[j][-1] and np.diff(g[j][0],axis=0).min()>0 for j in [0,i,i+1])
    diff=(g[i][0]-g[i+1][0])*.5
    data[site,w]=(bool(valid),diff[:,0]-diff[:,1])
 def filt(y,w):
  u=np.arange(-2*w,2*w+1)/(2*w)
  k=-12*u*(1-u*u)**5
  n=65536
  assert n>=len(y)+len(k)-1
  return np.fft.irfft(np.fft.rfft(y,n)*np.fft.rfft(k,n),n)[2*w:2*w+len(y)]
 for site in ['core','sensor']:
  for p,q in [(576,1152),(576,2304),(576,3456),(1152,2304),(2304,3456)]:
   ok,x=data[site,p];ok2,y=data[site,q]
   X=filt(x,q);Y=filt(y,p)
   for lo,hi in [(12000-p-q,12000+p+q),(12000+p+q,T[-1]-q)]:
    m=(T>=max(T[0]+q,lo))&(T<=min(T[-1]-q,hi))
    if m.sum()<400:continue
    v,z=X[m],Y[m];a1=np.linalg.norm(v);a2=np.linalg.norm(z)
    out.append(dict(site=site,p=p,q=q,valid=ok and ok2,start=float(T[m][0]),end=float(T[m][-1]),late=bool(lo>12000),error=float(2*np.linalg.norm(v-z)/(a1+a2)),corr=float(v@z/(a1*a2)),rms=[float(b/np.sqrt(m.sum())) for b in (a1,a2)],ref=checks[0]))
 return digest,out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
