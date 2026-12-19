maps={'core': [999874.4141246886, 163.34188792471485, -10.153952073825344, 37.76473616967057, -18.284531887044984, 999732.823969675, -176.85686003234466, 143.22565574202295, 22.296477246867795, -3.319592918518478], 'sensor': [999918.8734669365, 152.84942740726208, -32.58265131240153, 82.45217597138348, -31.66812892176802, 999778.0940045485, -167.0883216311845, 111.53467658458439, 56.599879965368345, -16.715286065605046]}
periods={'core': [1083, 840], 'sensor': [1083, 1083]}
from pathlib import Path
exec(Path('analyze.py').read_text().split('def stats(')[0])
def worst(age,t):
 lag=2400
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
def vector(x,w):
 Z=np.stack([x+w,(x-w).conj()],axis=2)
 norm=np.linalg.norm(Z,axis=2)
 ip=(Z[:-1].conj()*Z[1:]).sum(2)
 coherence=abs(ip)/(norm[1:]*norm[:-1])
 return np.angle(ip),norm,coherence
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(38401,5,388))
 data=json.loads(Path(name).read_text());out=[]
 for i,row in enumerate(data['rows']):
  u=a[:,i]
  q=u[:,5:9:2]+1j*u[:,6:9:2]
  v=u[:,9:13:2]+1j*u[:,10:13:2]
  r=(u[:,13:].reshape(-1,3,125)[:,1]-1)@proj
  for site,x,w in [('core',q[8:-8],-1j*v[8:-8]/mass),('sensor',r[8:-8],-1j*velocity(r)/mass)]:
   z=x+w
   vt,vn,co=vector(x,w)
   phys=row['retention']>=.5 and row['energy']<=1e-5 and row['charge']<.001
   first=z[:,0]
   opposite=(x-w)[:,0].conj()
   A=(first+opposite)/2;B=(first-opposite)/2
   assert abs(abs(first)**2-abs(opposite)**2-4*(A.conj()*B).real).max()<1e-10
   def avg(y):return np.convolve(y,np.ones(97)/97,'valid')
   P=avg(abs(first)**2);M=avg(abs(opposite)**2)
   t=28+np.arange(len(P))*.5
   theta=np.arccos(np.clip((P-M)/(P+M),-1,1))
   phase=np.unwrap(np.angle(avg(A.conj()*B)))
   ids=np.flatnonzero(M>P)
   obs=float(t[ids[0]]+24) if len(ids) else None
   for end in [4804,6004]:
    fit=(t>=1204)&(t<=end)
    for kind,y in [('polar',theta),('relative',phase)]:
     for harmonic in (False,True):
      cols=[t/1000,np.ones_like(t)]
      if harmonic:
       for period in (1083,840):
        cols.extend([np.sin(2*np.pi*t/period),np.cos(2*np.pi*t/period)])
      X=np.stack(cols,axis=1)
      beta=np.linalg.lstsq(X[fit],y[fit],rcond=None)[0]
      slope,base=beta[:2]
      target=np.pi/2*(-1 if kind=='relative' and slope<0 else 1)
      pred=float((target-base)*1000/slope+24) if abs(slope)>1e-10 else None
      err=abs(pred-obs)/obs if obs and pred and min(pred,obs)>end+24 else None
      out.append(dict(site=site,eps=row['eps'],end=end,kind=kind,harmonic=harmonic,obs=obs,pred=pred,err=err,passed=bool(phys and err!=None and err<.1),rms=np.sqrt(np.mean((X[fit]@beta-y[fit])**2))))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
