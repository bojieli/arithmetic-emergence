maps={'core': [999874.4141246886, 163.34188792471485, -10.153952073825344, 37.76473616967057, -18.284531887044984, 999732.823969675, -176.85686003234466, 143.22565574202295, 22.296477246867795, -3.319592918518478], 'sensor': [999918.8734669365, 152.84942740726208, -32.58265131240153, 82.45217597138348, -31.66812892176802, 999778.0940045485, -167.0883216311845, 111.53467658458439, 56.599879965368345, -16.715286065605046]}
periods={'core': [1083, 840], 'sensor': [1083, 1083]}
from pathlib import Path
exec(Path('analyze.py').read_text().split('def stats(')[0])
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(19201,5,388))
 out=[];control={}
 assert abs(a[0,:,5:13]-a[0,0,5:13]).max()<1e-12
 for idx in range(5):
  u=a[:,idx]
  row=json.loads(Path(name).read_text())['rows'][idx]
  assert row['lam']==1
  q=u[:,5:9:2]+1j*u[:,6:9:2]
  v=u[:,9:13:2]+1j*u[:,10:13:2]
  r=(u[:,13:].reshape(-1,3,125)[:,1]-1)@proj
 
  for site,z in [('core',(q-1j*v/mass)[8:-8]),('sensor',r[8:-8]-1j*velocity(r)/mass)]:
   p=np.unwrap(np.angle(z),axis=0)
   delta=p[4800:]-p[2400:-2400]
   assert delta.min()>0
   valid=row['core'] and row['retention']>=.5 and row['charge']<.001 and row['energy']<=1e-5 and (site=='core' or row['far'])
   t=4+1200*(p-p[0])/[480.413,416.719]
   from scipy.optimize import linprog
   T=np.arange(len(p)-2400)*.5
   lag=2400
   for degree in (5,):
    angle=2*np.pi*t/periods[site]
    basis=np.stack([4800*((t-4800)/4800)**k for k in range(1,4)]+[4800*np.sin(angle),4800*np.cos(angle)],axis=2)
    age=(basis*np.array(maps[site]).reshape(2,degree)).sum(2)*1e-6
    forward=bool(np.diff(age,axis=0).min()>0)
    elapsed=age[2400:]-age[2400]
    if idx==0:control[site]=elapsed
    change=float(abs(elapsed-control[site]).max())
    X,Y=elapsed.T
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
     out.append(dict(eps=row["eps"],change=change,site=site,valid=valid,forward=forward,label=label,short=fixed(1200),standard=fixed(lag),maximum=maximum,start=T[i]+1204,end=T[j]+1204))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
