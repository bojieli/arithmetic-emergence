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
  k=2400;x=.867418;c=.999501
  A,B=delta.T
  L=(c*B-x*A)/(x+c);U=(B-c*x*A)/(1+c*x)
  d=np.zeros(len(p))
  for i in range(2*k,len(p),k):
   j=min(len(p),i+k)
   d[i:j]=np.clip(0.,d[i-k:j-k]+L[i-2*k:j-2*k],d[i-k:j-k]+U[i-2*k:j-2*k])
  def stats(phase):
   adv=(phase[2*k:]-phase[k:-k])*[x,1.]
   mean=adv.mean(1)
   ratio=adv/mean[:,None]
   return 1e6*abs(np.diff(ratio,axis=1)).max(),1e6*abs(mean/mean[0]-1).max()
  corrected=p+d[:,None]*[1.,-1.]
  step=np.diff(corrected,axis=0)
  baseline,original=stats(p)
  err,drift=stats(corrected)
  out.append(dict(site=site,valid=valid,amplitude=abs(d).max(),step=step.min(),maximum=step.max(),baseline=baseline,ppm=err,original=original,drift=drift,passed=bool(step.min()>0 and step.max()<np.pi and err<=500 and abs(d).max()<(.075 if site=='core' else .025))))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
