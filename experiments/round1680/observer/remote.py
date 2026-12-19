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
maps={('core', 1): [998633.0870062289, 998433.242951378], ('core', 3): [998646.9027745547, -33.88184830497048, 21.32190812453056, 998424.4690895244, -14.141414390153185, 37.07362648236411], ('core', 5): [998692.7601230018, 27.333833787086025, 7.328413506956464, 21.261281664029656, -7.450167212062827, 998464.1673529635, 12.378761524640314, 23.30133979365809, 11.000242213451891, -5.379595197383098], ('sensor', 1): [998707.3628030476, 998722.3912072559], ('sensor', 3): [998708.7659626547, 27.013240337203424, 2.676631309670858, 998723.2532745117, 87.3350458894218, -176.237065117686], ('sensor', 5): [998664.2950385151, 5.313856584342067, 16.481412751734396, 44.99581020785912, -16.328456621428177, 998457.249952568, -18.336783965693023, 20.308891823282984, 27.842806392117488, -9.931713178730224]}
periods={'core': [1130, 874], 'sensor': [1130, 1130]}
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
 return x,C,m,np.column_stack([z,y]),gap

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
  levels,C,m,y,gap=result
  x.update(axis=bool(np.array_equal(levels,perm//5%5)),groups=bool(np.array_equal(C,perm[:,None]%25==perm[None,:]%25)))
  if not (np.array_equal(g,g2) and speed.min()>0 and info['corr']>.05):continue
  exact=bool(np.array_equal(g,truth[np.ix_(perm,perm)]))
  age,ok=readout(y)
  err=float(abs(age-ref).max())
  good=bool(x['axis'] and x['groups'] and exact and abs(lam-1)<.01 and abs(np.sqrt(speed/(.95/4))-1).max()<.01 and np.ptp(speed)<=.05 and valid and ok and err<.05 and abs(m-mass).max()<1e-8 and row['core'] and row['far'] and row['retention']>=.5 and row['charge']<.001 and row['energy']<=1e-5)
  x.update(accepted=True,wrong=not exact,error=err,valid=good,worst=float(abs(np.sqrt(speed/(.95/4))-1).max()))
  x.update(gap=float(gap),legible=bool(ok),exact=exact)
  if not (valid and ok):continue
  ca,cok=clock('sensor',z,row)
  obs,ook=clock('sensor',y,row)
  T=np.arange(len(ca))*.5
  shift=[0,.02,-.02,.02,-.02][arm]*incident(T+1204,10.,576,12000,arm>2)
  tau=T+shift
  x.update(deviation=float(abs(obs-ca).max()),maximum=max(worst(obs,tau)),clean=max(worst(ca,tau)),short=max(worst(obs,tau,1200)),late=max(worst(obs[22792:],T[22792:])))
  x['passed']=bool(good and cok and ook and row['pre']<1e-8 and x['deviation']<.05 and x['maximum']<=500)
 return hashlib.sha256(a).hexdigest(),out
def allarms(name):
 rows=[]
 for arm in range(5):
  sha,rr=sample(name,16800+arm,arm)
  rows.extend(rr)
 return sha,rows
print(json.dumps({n:allarms(n) for n in names},allow_nan=False))
