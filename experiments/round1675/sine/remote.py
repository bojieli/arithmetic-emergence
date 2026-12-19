maps={('core', 1): [998633.0870062289, 998433.242951378], ('core', 3): [998646.9027745547, -33.88184830497048, 21.32190812453056, 998424.4690895244, -14.141414390153185, 37.07362648236411], ('core', 5): [998692.7601230018, 27.333833787086025, 7.328413506956464, 21.261281664029656, -7.450167212062827, 998464.1673529635, 12.378761524640314, 23.30133979365809, 11.000242213451891, -5.379595197383098], ('sensor', 1): [998707.3628030476, 998722.3912072559], ('sensor', 3): [998708.7659626547, 27.013240337203424, 2.676631309670858, 998723.2532745117, 87.3350458894218, -176.237065117686], ('sensor', 5): [998664.2950385151, 5.313856584342067, 16.481412751734396, 44.99581020785912, -16.328456621428177, 998457.249952568, -18.336783965693023, 20.308891823282984, 27.842806392117488, -9.931713178730224]}
periods={'core': [1130, 874], 'sensor': [1130, 1130]}
from pathlib import Path
exec(Path('analyze.py').read_text().split('def stats(')[0])
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(38401,5,388))
 u=a[:,2]
 row=json.loads(Path(name).read_text())['rows'][2]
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
  t=4+1200*(p-p[0])/[480.413,416.719]
  from scipy.optimize import linprog
  T=np.arange(len(p)-2400)*.5
  lag=2400
  for degree in (1,3,5):
   angle=2*np.pi*t/periods[site]
   basis=np.stack([9600*((t-9600)/9600)**k for k in range(1,4)]+[9600*np.sin(angle),9600*np.cos(angle)],axis=2)[:,:,:degree]
   age=(basis*np.array(maps[site,degree]).reshape(2,degree)).sum(2)*1e-6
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
    out.append(dict(degree=degree,site=site,valid=valid,forward=forward,label=label,short=fixed(1200),standard=fixed(lag),maximum=maximum,start=T[i]+1204,end=T[j]+1204))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
