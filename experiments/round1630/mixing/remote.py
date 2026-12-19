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
 for site,y,w in [('core',q[8:-8],-1j*v[8:-8]/mass),('sensor',r[8:-8],-1j*velocity(r)/mass)]:
  z=(y+w)/2
  p=np.unwrap(np.angle(z),axis=0)
  assert np.all((np.diff(p,axis=0)>0)&(np.diff(p,axis=0)<np.pi))
  D=(y-w)/(2*z)
  peak=float(abs(D).max())
  valid=row['retention']>=.5 and row['core'] and row['charge']<.001 and row['energy']<=1e-5 and (site=='core' or row['far'])
  for width in (48,96,160):
   idx=np.array([2960,15460])[:,None]-8+np.arange(-width,width+1)
   weights=np.hanning(2*width+1)
   def mean(x):return np.average(x,axis=1,weights=weights)
   base=mean(p[idx+2400]-p[idx])
   H=base[1]/base[0]
   def ppm(lo,hi):return float(1e6*(1-np.sqrt(min(1.,hi[0]/lo[1],hi[1]/lo[0]))))
   for rho in (.1,.25,.5):
    r=rho*peak
    rec=dict(site=site,width=width,rho=rho,peak=peak,valid=valid,original=ppm(H,H),bound=None,sampled=None)
    out.append(rec)
    if r>=1:continue
    x=rho*D[idx];b=rho*D[idx+2400]
    c=np.array([mean(b**k-x**k)*((-1)**(k+1)/k) for k in range(1,65)])
    err=2*r**65/(65*(1-r))+1e-8
    lower=base[0]-abs(c[:,0]).sum(0)-err
    if lower.min()<=0:continue
    delta=(abs(c[:,1]-H*c[:,0]).sum(0)+err*(1+H))/lower
    if (H-delta).min()<=0:continue
    samples=[H]
    for phase in np.exp(2j*np.pi*np.arange(32)/32):
     a0,a1=base+mean(np.angle(1+phase*b)-np.angle(1+phase*x))
     samples.append(a1/a0)
    assert (abs(np.array(samples)-H)<=delta).all()
    rec.update(bound=ppm(H-delta,H+delta),sampled=ppm(np.min(samples,0),np.max(samples,0)))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
