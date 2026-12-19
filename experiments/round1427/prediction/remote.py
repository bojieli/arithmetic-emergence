from pathlib import Path
import json,hashlib,sys
sys.path.insert(0,'.')
exec(Path('analyze.py').read_text().split('def run(name):')[0])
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
def process(name):
 data=json.loads(Path(name).read_text())['rows']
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
   knots=tables[('observer' if noise else 'site')+'29400'][::2]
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
   assert abs(b/data[2+int(noise==1e-5)]['pulse']-10*np.sign(b))<1e-10
   forecast=5*np.sign(b)*(weak1-weak2)+50*(weak1+weak2)
   late=t>=2600
   actual=forced-control
   err=peak((forecast-actual)[late])
   def endpoint(u):return max(peak(u),abs(u[0]-u[1]))
   rows.append(dict(seed=seed,h=h,dt=d,noise=noise,width=width,b=b,end=peak(final),endpair=float(abs(final[0]-final[1])),common=float(final.mean()),difference=float(final[0]-final[1]),forecastCommon=float(forecast[-1].mean()),forecastDiff=float(forecast[-1,0]-forecast[-1,1]),actual=bool(endpoint(final)<=.05),predicted=bool(endpoint(forecast[-1])<=.05),error=err,relative=err/peak(actual[late])))
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({n:process(n) for n in names},allow_nan=False))
