from pathlib import Path
exec(Path('analyze.py').read_text().split('def stats(')[0])
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(19201,5,388))
 u=a[:,4]
 row=json.loads(Path(name).read_text())['rows'][4]
 assert row['lam']==1
 q=u[:,5:9:2]+1j*u[:,6:9:2]
 v=u[:,9:13:2]+1j*u[:,10:13:2]
 r=(u[:,13:].reshape(-1,3,125)[:,1]-1)@proj
 out=[]
 for site,z in [('core',(q-1j*v/mass)[8:-8]),('sensor',r[8:-8]-1j*velocity(r)/mass)]:
  p=np.unwrap(np.angle(z),axis=0)
  delta=p[4800:]-p[2400:-2400]
  assert delta.min()>0
  valid=row['core'] and row['retention']>=.5 and row['charge']<.001 and row['energy']<=1e-5 and (site=='core' or row['far'])
  A,B=np.concatenate([p[2400+k:]-p[2400:-k] for k in range(2400,len(p)-2400,2400)]).T
  c=.9995
  def gains(b):
   t=2*b
   return (c*(B-t)/(A+t)).max(),((B+t)/(c*(A-t))).min()
  lo,hi=0.,1.
  for _ in range(40):
   mid=(lo+hi)/2
   l,u=gains(mid)
   if l>u:lo=mid
   else:hi=mid
  b=hi+1e-6
  l,u=gains(b)
  if l>u:
   out.append(dict(site=site,valid=valid,minimum=lo,amplitude=None,step=None,maximum=None,ppm=None,gain=None,passed=False))
   continue
  x=(l+u)/2
  A,B=delta.T
  L=(c*B-x*A)/(x+c);U=(B-c*x*A)/(1+c*x)
  n=len(p)-2400;k=2400
  low=np.full(n,-b);high=np.full(n,b)
  for i in range(k,n,k):
   j=min(n,i+k)
   low[i:j]=np.maximum(-b,low[i-k:j-k]+L[i-k:j-k])
   high[i:j]=np.minimum(b,high[i-k:j-k]+U[i-k:j-k])
  assert np.all(low<=high)
  d=np.clip(0.,low,high)
  for i in reversed(range(k,n,k)):
   j=min(n,i+k)
   d[i-k:j-k]=np.clip(0.,np.maximum(low[i-k:j-k],d[i:j]-U[i-k:j-k]),np.minimum(high[i-k:j-k],d[i:j]-L[i-k:j-k]))
  assert abs(d).max()<=b+1e-10
  corrected=p+np.pad(d,(k,0),mode='edge')[:,None]*np.array([1.,-1.])
  steps=np.diff(corrected,axis=0)
  adv=(corrected[2*k:]-corrected[k:-k])*[x,1.]
  normalized=adv/adv.max(1,keepdims=True)
  err=1e6*max(abs(normalized-1).max(),abs(np.diff(normalized,axis=1)).max())
  out.append(dict(site=site,valid=valid,minimum=lo,amplitude=abs(d).max(),step=steps.min(),maximum=steps.max(),ppm=err,gain=x,passed=bool(steps.min()>0 and steps.max()<np.pi and err<=500+1e-6)))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
