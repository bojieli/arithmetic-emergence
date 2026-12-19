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
def clock(site,z,row):
  p=np.unwrap(np.angle(z),axis=0)
  delta=p[4800:]-p[2400:-2400]
  assert delta.min()>0
  valid=row['core'] and row['retention']>=.5 and row['charge']<.001 and row['energy']<=1e-5 and (site=='core' or row['far'])
  t=4+1200*(p-p[0])/[480.413,416.719]

  T=np.arange(len(p)-2400)*.5
  lag=2400
  for degree in (5,):
   angle=2*np.pi*t/periods[site]
   basis=np.stack([4800*((t-4800)/4800)**k for k in range(1,4)]+[4800*np.sin(angle),4800*np.cos(angle)],axis=2)
   age=(basis*np.array(maps[site]).reshape(2,degree)).sum(2)*1e-6
   forward=bool(np.diff(age,axis=0).min()>0)
   return age[2400:]-age[2400],bool(valid and forward)
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(38401,5,388))
 data=json.loads(Path(name).read_text())
 T=np.arange(35985)*.5
 out=[]
 for site in ('core','sensor'):
  for i,row in enumerate(data['rows']):
   u=a[:,i]
   q=u[:,5:9:2]+1j*u[:,6:9:2]
   v=u[:,9:13:2]+1j*u[:,10:13:2]
   r=(u[:,13:].reshape(-1,3,125)[:,1]-1)@proj
   z=(q-1j*v/mass)[8:-8] if site=='core' else r[8:-8]-1j*velocity(r)/mass
   age,valid=clock(site,z,row)
   if i==0:zero=age
   if i==1:predict=16*(age-zero)
   rec=dict(site=site,eps=row['eps'],valid=valid,prefix=row['prefix'])
   for label,ix in [('first',slice(None,16785)),('second',slice(16800,None)),('full',slice(None))]:
    rec[label]=max(worst(age[ix],T[ix]))
    if i==3:
     delta=age[ix]-zero[ix]
     rec[label+'Miss']=float(np.linalg.norm(delta-predict[ix])/np.linalg.norm(delta))
   out.append(rec)
 return data['sha256'],out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
