from fit import continuous
from estimator import solve
from measure import *
import sys
import json,re,hashlib
from pathlib import Path
def observe(trace,h,lam):
 graph,_,speed,ok,_,_=solve(trace[:2401],h,lam)
 if not ok:return None
 eig,U=np.linalg.eigh((4*np.eye(125)-graph)/8)
 bands=[np.where(np.abs(eig-l)<1e-9)[0] for l in np.unique(eig.round(11)) if l>1e-9]
 signal=trace[:,1]-1
 energy=np.sum((signal[:2401]@U)**2,axis=0)
 chosen=sorted(bands,key=lambda ix:float(energy[ix].sum()),reverse=True)[:2]
 if len(chosen)!=2:return None
 readings=[];masses=[];gaps=[]
 for ix in sorted(chosen,key=lambda ix:-eig[ix[0]]):
  m=np.sqrt(eig[ix[0]])
  q=signal@U[:,ix]
  z=q[8:-8]-1j*velocity(q)/m
  u=q[0]/np.linalg.norm(q[0])
  v=np.array([-147,360,-450,400,-225,72,-10])@q[:7]/30
  w=v-u*(u@v)
  gap=np.linalg.norm(w)/np.linalg.norm(v)
  if gap<1e-6:return None
  readings.append(z@(u+1j*w/np.linalg.norm(w)))
  masses.append(m);gaps.append(gap)
 return graph,speed,np.array(masses),np.stack(readings,axis=1),min(gaps)
def readout(z):
 p=np.unwrap(np.angle(z),axis=0)
 rates=(p[2384]-p[0])/1192
 age=(p[2400:]-p[2400])/rates
 steps=np.diff(p[2400:],axis=0)
 ok=bool((rates>0).all() and steps.min()>0 and steps.max()<np.pi and (abs(z[2400:])/abs(z[0])).min()>.05)
 return age,ok
def vec(k):
 a=np.fromstring(re.search(k+r'\[\d+\]=\{([^}]+)',Path('graph.h').read_text())[1],sep=',')
 return np.tile(a,5) if len(a)==25 else a.astype(int)
proj=np.stack([vec('r0')+1j*vec('i0'),vec('r1')+1j*vec('i1')],axis=1)/125
truth=np.zeros((125,125),bool)
for k in ['nx','px','ny','py']:truth[np.arange(125),vec(k)]=True
def incident(t,r,width):
 c=np.sqrt(.95)/1.75
 lo=np.maximum(-1,(t-r/c-2000)/width)
 hi=np.minimum(1,(t+r/c-2000)/width)
 ix=lo<hi
 x,w=np.polynomial.legendre.leggauss(8)
 u=(lo[ix,None]*(1-x)+hi[ix,None]*(1+x))/2
 v=np.zeros_like(t)
 v[ix]=width**2*(hi[ix]-lo[ix])*c/(4*r)*((1-u*u)**6@w)/(12/np.sqrt(11)*(10/11)**5)
 return v
def peak(x):return float(abs(x).max())

def correct(age,shift):
 out={}
 for width in [32,120,1200]:
  n=2*width
  denom=width+shift[n:]-shift[:-n]
  e=(age[n:]-age[:-n])/denom[:,None]-1
  out[width]=[peak(e),peak(e[:,0]-e[:,1])]
 return out
def paired(y,base,shift):
 q=y-base-shift[:,None]
 out={}
 for w in (32,120,1200):
  v=(q[2*w:]-q[:-2*w])/w
  out[w]=max(peak(v),peak(v[:,0]-v[:,1]))
 return out
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(9601,5,388))
 scale,h,d,code,probe,seed=Path(name).stem.split('_')
 scale=float(scale);truthB=.95/scale**2
 h=float(h);d=float(d);seed=int(seed);rows=[]
 weak=[0,.002,.01][int(probe)]
 z=a[:,:,5:9:2]+1j*a[:,:,6:9:2]-1j*(a[:,:,9:13:2]+1j*a[:,:,10:13:2])/mass
 p=np.unwrap(np.angle(z),axis=0)
 rates=(p[2400]-p[0])/1200
 rate_error=(p[4800:]-p[2400:-2400])/(1200*rates)-1
 control={}
 site=(p[2400:]-p[2400])/rates
 width=int(code)
 first=incident(np.arange(1200.,4800.5,.5),h,width)
 detector=incident(np.arange(1204.,4796.5,.5),10.,width)
 for i in range(5):
  lam=1.;e=.006
  worst=abs(np.column_stack((rate_error[:,i],rate_error[:,i,0]-rate_error[:,i,1]))).max(0)
  steps=np.diff(p[:,i],axis=0)
  core=bool((abs(z[:,i]/z[0,i])>.05).all() and steps.min()>0 and steps.max()<np.pi)
  retention=float(a[:,i,2].min()/a[0,i,1])
  charge=float(abs(a[:,i,4]/a[0,i,4]-1).max())
  energy=float(abs(a[-1,i,0]/a[0,i,0]-1))
  rng=np.random.default_rng([1340,seed,3,round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  clean=a[:,i,13:].reshape(-1,3,125)
  X=clean[:,:,perm]
  for noise in [1e-6,1e-5]:
   observed=X+rng.uniform(-noise,noise,X.shape)
   estimate,B=continuous(observed,h)
   identified=bool(estimate is not None and abs(estimate-lam)<.01 and B>0 and abs(np.sqrt(B/truthB)-1)<.01)
   result=observe(observed,h,estimate) if B is not None and B>0 else None
   x=dict(pulse=[0,weak,-weak,.02,-.02][i],age0=None,age1=None,latepair=None,lateindividual=None,seed=seed,h=h,dt=d,eps=e,noise=noise,accepted=result is not None,exact=False,inferred=False,bands=False,gap=None,readable=False,error=None,pair=None,individual=None,readout=False)
   x.update(width=width,first=correct((p[2400:,i]-p[2400,i])/rates[i],first*x['pulse']),detector=None)
   x.update(sitePaired=paired(site[:,i],site[:,0],first*x['pulse']),obsPaired=None)
   if result is not None:
    g,b,m,reading,gap=result
    exact=bool(np.array_equal(g,truth[np.ix_(perm,perm)]))
    inferred=bool(exact and np.ptp(b)<=.05 and np.max(abs(np.sqrt(b/truthB)-1))<.01)
    bands=bool(np.max(abs(m-mass))<1e-8)
    age,ok=readout(reading)
    if i==0:control[noise]=age
    if noise in control:x['obsPaired']=paired(age,control[noise],detector*x['pulse'])
    x['detector']=correct(age,detector*x['pulse'])
    q=(clean[:,1]-1)@proj
    ref,valid=readout(q[8:-8]-1j*velocity(q)/mass)
    err=float(abs(age-ref).max())
    drift=diff(age)-1
    late=drift[(2600-1204)*2:]
    x.update(age0=float(age[-1,0]),age1=float(age[-1,1]),latepair=float(abs(late[:,0]-late[:,1]).max()),lateindividual=float(abs(late).max()))
    x.update(exact=exact,inferred=inferred,bands=bands,gap=float(gap),readable=ok,error=err,pair=float(abs(drift[:,0]-drift[:,1]).max()),individual=float(abs(drift).max()),readout=bool(inferred and bands and ok and valid and err<.05))
   timing=bool(x['readout'] and max(x['pair'],x['individual'])<=.0005)
   physical=bool(core and retention>=.5 and charge<.001 and energy<=1e-5 and worst.max()<=.0005)
   x.update(scale=scale,truthB=truthB,scaled=float(a[:,i,3].min()/a[0,i,1]),estimate=estimate,B=B,identified=identified,lam=lam,core=core,retention=retention,charge=charge,energy=energy,ordinary=float(worst[0]),central=float(worst[1]),firstpair=float(worst[2]),physical=physical,timing=timing,joint=timing and physical and identified)
   rows.append(x)
 return hashlib.sha256(a).hexdigest(),rows
def empty_shift(t,r,width,c=np.sqrt(.95)/1.75):
 lo=np.maximum(-1,(t-r/c-2000)/width)
 hi=np.minimum(1,(t+r/c-2000)/width)
 ix=lo<hi
 x,w=np.polynomial.legendre.leggauss(8)
 u=(lo[ix,None]*(1-x)+hi[ix,None]*(1+x))/2
 v=np.zeros_like(t)
 v[ix]=width**2*(hi[ix]-lo[ix])*c/(4*r)*((1-u*u)**6@w)/(12/np.sqrt(11)*(10/11)**5)
 return v
def peak(x):return float(abs(x).max())
def process(name,data):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(9601,5,388))
 h=data[0]['h'];d=data[0]['dt'];seed=data[0]['seed']
 z=a[:,:,5:9:2]+1j*a[:,:,6:9:2]-1j*(a[:,:,9:13:2]+1j*a[:,:,10:13:2])/mass
 p=np.unwrap(np.angle(z),axis=0)
 ages={0:list(((p[2400:]-p[2400])/((p[2400]-p[0])/1200)).transpose(1,0,2))}
 for i in range(5):
  rng=np.random.default_rng([1340,seed,3,round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  X=a[:,i,13:].reshape(-1,3,125)[:,:,perm]
  for k,noise in enumerate([1e-6,1e-5]):
   obs=X+rng.uniform(-noise,noise,X.shape)
   row=data[2*i+k]
   if not row['readout']:continue
   age,ok=readout(observe(obs,h,row['estimate'])[3])
   assert ok and peak(age[-1]-[row['age0'],row['age1']])<1e-7
   ages.setdefault(noise,[]).append(age)
 rows=[]
 for noise,v in ages.items():
  if len(v)!=5:continue
  t=np.arange(len(v[0]))*.5+(1204 if noise else 1200)
  width=data[0].get('width',384)
  unit=empty_shift(t,10 if noise else h,width)
  for i in [3,4]:
   row=data[2*i+int(noise==1e-5)]
   b=row['pulse']
   y=v[i]-v[0];pred=b*unit[:,None]
   err=diff(v[i])/(1+diff(pred))-1
   drift=diff(v[i])-1
   pair=lambda a:peak(a[:,0]-a[:,1])
   assert abs(pair(drift)-row['pair' if noise else 'firstpair'])<1e-8
   assert abs(peak(drift)-(row['individual'] if noise else max(row['ordinary'],row['central'])))<1e-8
   gain=np.array(gains['observer' if noise else 'site'][:2])
   speed=np.sqrt(data[int(noise==1e-5)]['B']) if noise else np.sqrt(.95)/1.75
   inferred=b*empty_shift(t,10 if noise else h,width,speed)[:,None]
   knots=tables[('observer' if noise else 'site')+'29400']
   mid=knots.mean(1)
   def transform(age):
    a=age*gain
    assert (a[-1]<knots[-1]).all()
    out=np.column_stack([np.interp(a[:,j],knots[:,j],mid) for j in range(2)])
    assert np.diff(out,axis=0).min()>0
    return out
   forced=transform(v[i]);control=transform(v[0])
   final=forced[-1]-control[-1]
   weak1=transform(v[1])-control
   weak2=transform(v[2])-control
   ratio=b/data[2+int(noise==1e-5)]['pulse']
   assert abs(ratio) in (2.,10.)
   forecast=ratio*(weak1-weak2)/2+ratio**2*(weak1+weak2)/2
   late=t>=2600
   actual=forced-control
   err=peak((forecast-actual)[late])
   def endpoint(u):return max(peak(u),abs(u[0]-u[1]))
   r=diff(forced)/(1+diff(inferred))-1
   rate=max(peak(r),pair(r))
   other=bool(row['identified'] and row['readout'] and row['retention']>=.5 and row['charge']<.001 and row['energy']<=1e-5 and row['core']) if noise else True
   rows.append(dict(rate=rate,gap=pair(forced),other=other,seed=seed,h=h,dt=d,noise=noise,width=width,b=b,end=peak(final),endpair=float(abs(final[0]-final[1])),common=float(final.mean()),difference=float(final[0]-final[1]),forecastCommon=float(forecast[-1].mean()),forecastDiff=float(forecast[-1,0]-forecast[-1,1]),actual=bool(endpoint(final)<=.05),predicted=bool(endpoint(forecast[-1])<=.05),error=err,relative=err/peak(actual[late])))
 return hashlib.sha256(a).hexdigest(),rows

gains=json.loads(Path('gains.json').read_text())
tables={k:np.array(v) for k,v in json.loads(Path('tables.json').read_text()).items()}
digest,rows=run(sys.argv[1])
check,tests=process(sys.argv[1],rows)
assert digest==check
print(json.dumps(dict(sha256=digest,rows=rows,tests=tests),allow_nan=False))
