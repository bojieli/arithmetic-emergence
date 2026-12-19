from pathlib import Path
src=Path('analyze.py').read_text().split('def run(')[0]
assert src.count('z=q[8:-8]-1j*velocity(q)/m')==1
exec(src.replace('z=q[8:-8]-1j*velocity(q)/m','z=np.stack([q[8:-8]-1j*velocity(q)/m,q[8:-8],q[8:-8]-1j*velocity(q)/(m*trace[8:-8,1].mean(1)[:,None])])').replace('np.stack(readings,axis=1)','np.stack(readings,axis=2)'))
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
from functools import lru_cache
from scipy.fft import dst
@lru_cache(None)
def lattice(h,width):
 c=np.sqrt(.95)/1.75
 n=int(np.ceil((c*4800+86)/h))
 j=np.arange(1,n);u=(j*h/c-2000)/width
 w=np.maximum(0.,1-u*u)
 D=12/np.sqrt(11)*(10/11)**5
 weight=np.sqrt(2/n)*np.sin(np.pi*j*round(10/h)/n)/10
 omega=2*c/h*np.sin(np.pi*j/(2*n))
 A=weight*dst(c*width*w**6/(2*D),type=1,norm='ortho')/omega
 B=weight*dst(-6*c*u*w**5/D,type=1,norm='ortho')/omega**2
 def exact(t):return A@np.sin(omega*t)+B@(1-np.cos(omega*t))
 factor=2*np.cos(omega*.5)
 prev=A*np.sin(omega*1203.5)-B*np.cos(omega*1203.5)
 now=A*np.sin(omega*1204)-B*np.cos(omega*1204)
 base=B.sum()
 y=np.empty(7185)
 for k in range(len(y)):
  y[k]=base+now.sum()
  if k%400==0 or k==7184:assert abs(y[k]-exact(1204+.5*k))<1e-6
  prev,now=now,factor*now-prev
 return y
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(9601,5,388))
 rows=json.loads(Path(name).read_text())['rows']
 x=rows[0];h=x['h'];d=x['dt'];seed=x['seed']
 width=x.get('width',384)
 out=[];ages={};refs={}
 for i in (0,3,4):
  rng=np.random.default_rng([1340,seed,3,round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  clean=a[:,i,13:].reshape(-1,3,125)
  X=clean[:,:,perm]
  q=(clean[:,1]-1)@proj
  ref,valid=readout(q[8:-8]-1j*velocity(q)/mass)
  assert valid
  refs[i]=ref
  for j,noise in enumerate([1e-6,1e-5]):
   observed=X+rng.uniform(-noise,noise,X.shape)
   row=rows[2*i+j]
   assert row['noise']==noise
   if not row['readout'] or not row['identified']:continue
   estimate,B=continuous(observed,h)
   g,b,m,reading,gap=observe(observed,h,estimate)
   age,ok=readout(reading[0])
   assert ok and np.array_equal(g,truth[np.ix_(perm,perm)]) and abs(abs(age-ref).max()-row['error'])<1e-7
   assert abs(age[-1]-[row['age0'],row['age1']]).max()<1e-7
   for k,y in enumerate(reading):
    refz=[q[8:-8]-1j*velocity(q)/mass,q[8:-8],q[8:-8]-1j*velocity(q)/(mass*clean[8:-8,1].mean(1)[:,None])][k]
    reference,valid=readout(refz)
    val,ok=readout(y)
    err=float(abs(val-reference).max())
    ages[i,noise,k]=(val,valid and ok and err<.05,err)
 if training:
  assert seed==145 and h==1 and d==.125 and width==576
  yy=np.stack([ages[0,1e-6,k][0] for k in (0,2)])
  assert np.diff(yy,axis=1).min()>0
  return hashlib.sha256(a).hexdigest(),base64.b64encode(yy.tobytes()).decode()
 from scipy.interpolate import CubicSpline
 table=np.fromfile('/dev/shm/ae1605/table.bin',dtype='<f8').reshape(2,-1,2)
 assert hashlib.sha256(table).hexdigest()==expected
 t=np.arange(len(table[0]))*.5
 for noise in [1e-6,1e-5]:
  for i in [0,3,4]:
   if (i,noise,0) not in ages:continue
   pulse=rows[2*i]['pulse']
   continuum=t+pulse*incident(t+1204,10.,width)
   tau=t+pulse*lattice(h,width)
   for j,k in enumerate((0,2)):
    y,valid,err=ages[i,noise,k]
    model=[CubicSpline(table[j,:,l],t,extrapolate=False) for l in range(2)]
    pred=np.stack([model[l](y[:-32,l]) for l in range(2)],axis=1)
    assert np.isfinite(pred).all() and np.diff(pred,axis=0).min()>0
    for length in [32,120,1200]:
     m=2*length
     def score(z,tau=tau):
      e=(z[m:]-z[:-m])/(tau[m:-32]-tau[:-32-m])[:,None]-1
      return abs(e).max()*1e6,abs(e[:,0]-e[:,1]).max()*1e6
     ind,pair=score(pred)
     out.append(dict(seed=seed,h=h,dt=d,noise=noise,width=width,pulse=pulse,length=length,method=['original','local'][j],valid=bool(valid),individual=ind,pair=pair,old=max(score(pred,continuum)),reference=abs((tau[m:]-tau[:-m])/(continuum[m:]-continuum[:-m])-1).max()*1e6,gap=abs(pred[:,0]-pred[:,1]).max()))
 return hashlib.sha256(a).hexdigest(),out
import base64
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
