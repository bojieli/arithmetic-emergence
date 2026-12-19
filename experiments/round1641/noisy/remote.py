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
maps={'core': [999874.4141246886, 163.34188792471485, -10.153952073825344, 37.76473616967057, -18.284531887044984, 999732.823969675, -176.85686003234466, 143.22565574202295, 22.296477246867795, -3.319592918518478], 'sensor': [999918.8734669365, 152.84942740726208, -32.58265131240153, 82.45217597138348, -31.66812892176802, 999778.0940045485, -167.0883216311845, 111.53467658458439, 56.599879965368345, -16.715286065605046]}
periods={'core': [1083, 840], 'sensor': [1083, 1083]}
def clock(z):
  site='sensor'
  out=[]
  valid=True
  p=np.unwrap(np.angle(z),axis=0)
  t=4+1200*(p-p[0])/[480.413,416.719]
  from scipy.optimize import linprog
  T=np.arange(len(p)-2400)*.5
  lag=2400
  for degree in (5,):
   angle=2*np.pi*t/periods[site]
   basis=np.stack([4800*((t-4800)/4800)**k for k in range(1,4)]+[4800*np.sin(angle),4800*np.cos(angle)],axis=2)
   age=(basis*np.array(maps[site]).reshape(2,degree)).sum(2)*1e-6
   forward=bool(np.diff(age,axis=0).min()>0)
   X,Y=age[2400:].T
   for label,e in [('first',X-T),('second',Y-T),('difference',X-Y)]:
    def fixed(k):return float(2e6*abs(e[k:]-e[:-k]).max()/k)
    worst=(0.,0,0)
    for sign in (-1,1):
     v=sign*e*1e6
     rate=0.
     for _ in range(40):
      f=v-rate*T
      g=f[lag:]-np.minimum.accumulate(f[:-lag])
      j=int(g.argmax())+lag
      i=int(f[:j-lag+1].argmin())
      if g[j-lag]<=1e-5:break
      rate=float((v[j]-v[i])/(T[j]-T[i]))
      worst=max(worst,(rate,i,j))
     else:raise AssertionError('maximum search')
    maximum,i,j=worst
    assert maximum+1e-6>=fixed(lag)
    out.append(dict(site=site,valid=valid,forward=forward,label=label,short=fixed(1200),standard=fixed(lag),maximum=maximum,start=T[i]+1204,end=T[j]+1204))
  return age[2400:]-age[2400],out
def sample(name,trial):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(19201,5,388))
 u=a[:,4]
 row=json.loads(Path(name).read_text())['rows'][4]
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
 assert abs(stats(z,8)[1]-row['remote'])<1e-6
 out=[]
 for noise in [1e-6,1e-5]:
  Y=X+rng.uniform(-noise,noise,X.shape)
  Z=Y[:2401]
  est,B=continuous(Z,h)
  x=dict(trial=trial,h=h,dt=d,seed=seed,noise=noise,estimate=est,pre=False,accepted=False,wrong=False,valid=False)
  out.append(x)
  if est is None:continue
  g,_,v,ok,margin,_=solve(Z,h,est)
  x.update(margin=margin,pre=bool(ok),reciprocal=bool(np.array_equal(g,g.T)))
  if margin<.1 or not x['reciprocal']:continue
  info,speed=fit(Z,h,g)
  lam=info['value']
  result=observe(Y,h,lam)
  x.update(lam=lam,corr=info['corr'])
  if result is None:continue
  g2,b,m,y,gap=result
  if not (np.array_equal(g,g2) and speed.min()>0 and info['corr']>.05):continue
  exact=bool(np.array_equal(g,truth[np.ix_(perm,perm)]))
  age,ok=readout(y)
  err=float(abs(age-ref).max())
  good=bool(exact and abs(lam-1)<.01 and abs(np.sqrt(speed/(.95/4))-1).max()<.01 and np.ptp(speed)<=.05 and valid and ok and err<.05 and abs(m-mass).max()<1e-8 and row['core'] and row['far'] and row['retention']>=.5 and row['charge']<.001 and row['energy']<=1e-5)
  x.update(accepted=True,wrong=not exact,error=err,valid=good,worst=float(abs(np.sqrt(speed/(.95/4))-1).max()))
  if not good:continue
  clean_age,control=clock(z)
  obs,metrics=clock(y)
  x.update(clean=max(v['maximum'] for v in control),maximum=max(v['maximum'] for v in metrics),short=max(v['short'] for v in metrics),forward=metrics[0]['forward'],deviation=float(abs(obs-clean_age).max()),metrics=metrics)
  x['passed']=x['forward'] and x['maximum']<=500
 return hashlib.sha256(a).hexdigest(),out
def both(name):
 d,x=sample(name,1622)
 e,y=sample(name,1641)
 assert d==e
 return d,x+y
print(json.dumps({n:both(n) for n in names},allow_nan=False))
