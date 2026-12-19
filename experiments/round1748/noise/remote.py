from pathlib import Path
import numpy as np,base64,json,hashlib
exec(Path('analyze.py').read_text().split('def run(')[0])
original=solve
solver=Path('estimator.py').read_text()
assert solver.count(' adj=cy-B*cz')==1
exec(solver.replace('def solve(', 'def variant(').replace(' adj=cy-B*cz',''' adj=cy-B*cz
 if method=='average':adj=(adj+adj.T)*.5
 if method in ('joint','sparse'):
  C=U.T@U
  D=U.T@(Y-Z*B)
  eig,V=np.linalg.eigh(C)
  den=eig[:,None]+eig[None,:]
  rhs=D+D.T
  H=V.T@rhs@V
  adj=V@np.divide(H,den,out=np.zeros_like(H),where=den>eig[-1]*9e-12)@V.T
  assert np.linalg.norm(C@adj+adj@C-rhs)<1e-7*np.linalg.norm(rhs)
  assert np.max(abs(adj-adj.T))<1e-5
  adj=(adj+adj.T)*.5
 if method=='sparse':
  np.fill_diagonal(adj,-np.inf)
  order=np.argsort(adj,axis=0)[::-1]
  global ranking
  ranking=order.copy()
  adj=np.zeros_like(adj)
  for j in range(125):
   idx=order[:8,j]
   design=np.column_stack((U[:,idx],Z[:,j]))
   theta,_,rank,_=np.linalg.lstsq(design,Y[:,j],rcond=3e-6)
   assert rank==9
   adj[idx,j]=theta[:-1]
   B[j]=theta[-1]
  adj=.5*(adj+adj.T)'''))
method='sparse'
solve=variant
def readings(X,h,g,lam):
 x=X[:,1];c=x[8:-8]
 a=np.zeros_like(c)
 for k in range(1,9):
  w=(-1)**(k+1)*2*comb(16,8+k)/(k*k*comb(16,8)*.25)
  a+=w*(x[8+k:len(x)-8+k]-c+(x[8-k:len(x)-8-k]-c))
 lap=((10+h)*(X[8:-8,2]-c)+(10-h)*(X[8:-8,0]-c))/(10*h*h)
 U,apply,_=transform(c,lam)
 w=(1-(np.arange(-6,7)/6)**2)**6
 w/=w.sum()
 def avg(v):return np.lib.stride_tricks.sliding_window_view(v,13,axis=0)@w
 return avg(a-apply(U@g-4*U)/16),avg(lap)
def instrument(y,x):
 z=(x[64:]+x[:-64])/2
 x=x[32:-32];y=y[32:-32]
 den=(x*z).sum(0)
 corr=abs(den)/np.sqrt((x*x).sum(0)*(z*z).sum(0))
 return (y*z).sum(0)/den,float(corr.min())
def fit(X,h,g):
 y0,x=readings(X,h,g,0.)
 yh,_=readings(X,h,g,.5)
 y1,_=readings(X,h,g,1.)
 quad=2*(y1+y0-2*yh)
 lin=y1-y0-quad
 z=(x[64:]+x[:-64])/2
 xx=x[32:-32]
 den=(xx*z).sum(0)
 def proj(y):
  v=y[32:-32]
  b=(v*z).sum(0)/den
  return b,(v-b*xx).ravel()
 (a,A),(b,B),(c,C)=map(proj,(y0,lin,quad))
 roots=[float(r.real) for r in np.roots([2*(C@C),3*(B@C),B@B+2*(A@C),A@B]) if abs(r.imag)<1e-8]
 def loss(t):
  e=A+t*(B+t*C)
  return float(e@e)
 t=min([0.,1.]+[v for v in roots if 0<v<1],key=loss)
 check=float(abs(y0+.37*(lin+.37*quad)-readings(X,h,g,.37)[0]).max())
 u,corr=instrument(*readings(X,h,g,t))
 error=float(abs(u-a-t*(b+t*c)).max())
 assert check<1e-11 and error<1e-9
 return dict(value=t,stationary=min(roots,key=lambda v:abs(v-t)) if roots else None,check=check,error=error,corr=corr),u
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
coeff={('core', 4): [[-0.7928937573124935, -0.6146694095645081, 0.010642301050866066, 0.00669201714571124], [-0.3314773993603485, 50.028248629006356, 0.00644553556599099, 0.13248136089109003]], ('core', 6): [[1.4401211795045283, -0.597299127059392, 0.010718207848452005, -0.0028492777149051883, -0.02283474294729488, 0.183150099618812], [1.455392232107545, 43.549087208592475, 0.006464294219659084, 0.2948667078413787, -0.01950685214257995, 0.2934127249829917]], ('core', 10): [[-0.22239783901551935, -0.3883952357756221, -0.002102693164595937, -0.5326307476899722, 0.005625164244560127, 0.21646747535441171, -0.025628808295912478, -0.9242296608768348, 0.02799946602766979, 1.318613109340145], [0.8330082165773728, 6.792978928546872, 0.004061735827649986, -0.5417827923926082, -0.009893936565199497, 0.48377306700802847, -0.008842384537608505, -0.36152995509798685, 0.006904840146762346, 1.0306413605057432]], ('sensor', 4): [[0.5353940956845209, 3.9852901269915044, 0.019201651005805453, 0.003981686829191015], [-0.10950472147830893, 32.26396815858833, 0.008577339454369606, -0.09822094969753606]], ('sensor', 6): [[1.022919149468127, 3.639516252219138, 0.020105820038182492, -0.032941246162891964, -0.020693632388086743, 0.892285763081398], [1.6904224729663568, -53.7759868543314, 0.009058485371763713, 0.12264446106335523, -0.020738986318918774, 0.8424400261244609]], ('sensor', 10): [[-0.7310944437963004, 0.1435461746684847, 0.005678820173704621, -0.4415998521062739, 0.016628497984155593, 0.9851734702344748, -0.031787942398484315, -0.9067444031350983, 0.031211867000429442, 1.0982033213996905], [0.5858966698798667, -2.681215099245529, 0.009280952287182757, 0.3108974192695995, -0.001817452903408413, -0.32455833389492095, -0.010801663860975239, 1.6751594000101742, 0.0027834925440215273, -1.417731921239022]]}
run=int(Path.cwd().name[2:])
def clock(site,r,m,row,i):
  X,W=r[8:-8],-1j*velocity(r)/m
  T=np.arange(35945)*.5+1204
  h=10.
  z=X+W
  p=np.unwrap(np.angle(z),axis=0)
  def avg(y):
   s=np.vstack((np.zeros(2),np.cumsum(y,axis=0)))
   return (s[49:]-s[:-49])/49
  phase=avg(p-p[0])
  power=abs(z)**2+abs(X-W)**2
  A=avg(np.log(power))
  B=avg(abs(X-W)**2/power)
  if site=='sensor':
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

  p=np.exp((Y-Y[:1])/144)
  f=np.concatenate([f,np.stack([integral(p*a)/p for a in (d,b)],axis=2)],axis=2)
  y=Y+(f*np.array(coeff[site,6])).sum(2)
  return y-y[0],bool(ok and np.diff(y,axis=0).min()>0),t
def standing(trace,g):
 eig,U=np.linalg.eigh((4*np.eye(125)-g)/8)
 bands=[np.where(abs(eig-l)<1e-9)[0] for l in np.unique(eig.round(11)) if l>1e-9]
 signal=trace[:,1]-1
 energy=np.sum((signal[:2401]@U)**2,axis=0)
 high,low=sorted(sorted(bands,key=lambda ix:-energy[ix].sum())[:2],key=lambda ix:-eig[ix[0]])
 launch=signal[0]@U[:,high]@U[:,high].T
 x=np.empty(125,dtype=int)
 x[np.argsort(launch)]=np.repeat(np.argsort(np.sin(2*np.pi*np.arange(5)/5)),25)
 edge=g.astype(bool)
 dx=(x[None,:]-x[:,None])%5
 forward=edge&(dx==1)
 same=edge&(dx==0)
 if not ((forward.sum(0)==1).all() and (forward.sum(1)==1).all() and (same.sum(1)==2).all()):return None
 nxt=forward.argmax(1)
 if not np.array_equal(nxt[nxt[nxt[nxt[nxt]]]],np.arange(125)):return None
 idx=np.flatnonzero(x==0)
 G=same[np.ix_(idx,idx)]
 groups=G|(G@G)
 if not ((groups.sum(1)==5).all() and np.array_equal(groups@groups,groups)):return None
 C=np.zeros_like(edge)
 for _ in range(5):
  C[np.ix_(idx,idx)]=groups
  idx=nxt[idx]
 if not np.array_equal(C.astype(float)@g,g@C.astype(float)):return None
 m=np.sqrt([eig[high[0]],eig[low[0]]])
 q=signal@np.exp(2j*np.pi*x/5)/125
 z=q[8:-8]-1j*velocity(q)/m[0]
 r=signal@(C@U[:,low]/5)
 u=r[0]/np.linalg.norm(r[0])
 v=np.array([-147,360,-450,400,-225,72,-10])@r[:7]/30
 w=v-u*(v@u)
 gap=np.linalg.norm(w)/np.linalg.norm(v)
 if gap<.1:return None
 y=(r[8:-8]-1j*velocity(r)/m[1])@(u+1j*w/np.linalg.norm(w))
 return x,C,m,np.column_stack([z,y]),gap,np.column_stack([q,(r@(u+1j*w/np.linalg.norm(w)))/np.sqrt(250)])

def sample(name,trial,arm):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(38401,5,388))
 u=a[:,arm]
 row=json.loads(Path(name).read_text())['rows'][arm]
 _,h,d,_,_,seed=Path(name).stem.split('_')
 seed=int(seed);h=float(h);d=float(d)
 assert row['lam']==1
 rng=np.random.default_rng([trial,seed,round(1000*h),round(100000*d)])
 perm=rng.permutation(125)
 clean=u[:,13:].reshape(-1,3,125)
 X=clean[:,:,perm]
 q=(clean[:,1]-1)@proj
 z=q[8:-8]-1j*velocity(q)/mass
 ref,valid=readout(z)
 if row['remote']!=None:assert abs(stats(z,8)[1]-row['remote'])<1e-6
 out=[]
 for noise in [1e-6,1e-5]:
  Y=X+rng.uniform(-noise,noise,X.shape)
  Z=Y[:2401]
  est,B=continuous(Z,h)
  x=dict(arm=arm,trial=trial,h=h,dt=d,seed=seed,noise=noise,estimate=est,pre=False,accepted=False,wrong=False,valid=False)
  out.append(x)
  if est is None:continue
  g,_,v,ok,margin,_=solve(Z,h,est)
  x.update(margin=margin,pre=bool(ok),reciprocal=bool(np.array_equal(g,g.T)))
  if margin<.1 or not x['reciprocal']:continue
  info,speed=fit(Z,h,g)
  lam=info['value']
  g2,_,_,accepted,_,_=solve(Z,h,lam)
  result=standing(Y,g2) if accepted else None
  x.update(lam=lam,corr=info['corr'])
  if result is None:continue
  levels,C,m,y,gap,rproj=result
  x.update(axis=bool(np.array_equal(levels,perm//5%5)),groups=bool(np.array_equal(C,perm[:,None]%25==perm[None,:]%25)))
  if not (np.array_equal(g,g2) and speed.min()>0 and info['corr']>.05):continue
  exact=bool(np.array_equal(g,truth[np.ix_(perm,perm)]))
  age,ok=readout(y)
  err=float(abs(age-ref).max())
  good=bool(x['axis'] and x['groups'] and exact and abs(lam-1)<.01 and abs(np.sqrt(speed/(.95/4))-1).max()<.01 and np.ptp(speed)<=.05 and valid and ok and err<.05 and abs(m-mass).max()<1e-8 and row['core'] and row['far'] and row['retention']>=.5 and row['charge']<.001 and row['energy']<=1e-5)
  x.update(accepted=True,wrong=not exact,error=err,valid=good,worst=float(abs(np.sqrt(speed/(.95/4))-1).max()))
  x.update(gap=float(gap),legible=bool(ok),exact=exact)
  if not (valid and ok):continue
  ca,cok,tau=clock('sensor',q,mass,row,arm)
  obs,ook,_=clock('sensor',rproj,m,row,arm)
  T=np.arange(len(ca))*.5
  late=12792 if run==1726 else 22792 if run==1676 else 27392
  e=obs-(tau-tau[0])[:,None]
  x.update(peak=float(max(abs(e).max(),abs(e[:,0]-e[:,1]).max())),deviation=float(abs(obs-ca).max()),maximum=max(worst(obs,tau)),clean=max(worst(ca,tau)),cleanShort=max(worst(ca,tau,1200)),short=max(worst(obs,tau,1200)),late=max(worst(obs[late:],T[late:],1200)))
  x['passed']=bool(good and cok and ook and row['pre']<1e-8 and x['deviation']<.05 and x['short']<=500)
 return hashlib.sha256(a).hexdigest(),out
def allarms(name):
 rows=[]
 for arm in range(5):
  sha,rr=sample(name,16800+arm,arm)
  rows.extend(rr)
 return sha,rows
print(json.dumps({n:allarms(n) for n in names},allow_nan=False))
