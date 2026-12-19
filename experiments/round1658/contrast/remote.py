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
def powers(x):
 y=x[:7].reshape(7,5,25)
 r=(y-y.mean(1,keepdims=True)).reshape(7,125)
 d=r[0];v=np.array([-147,360,-450,400,-225,72,-10])@r/30
 assert np.all(truth.sum(0)==4) and np.array_equal(truth,truth.T)
 U=float(d@(4*d-truth@d)/1000)
 assert U>=-1e-15
 return np.array([np.mean(d*d),U,U+np.mean(v*v)])
def sample(name,train=False):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(19201,5,388))
 data=json.loads(Path(name).read_text())
 T=np.arange(16785)*.5
 out=[];slopes={}
 for site in ('core','sensor'):
  ages=[];gates=[]
  for i,row in enumerate(data['rows'][:2] if train else data['rows']):
   u=a[:,i]
   sensor=u[:,13:].reshape(-1,3,125)[:,1]-1
   power=powers(sensor)
   q=u[:,5:9:2]+1j*u[:,6:9:2]
   v=u[:,9:13:2]+1j*u[:,10:13:2]
   r=sensor@proj
   z=(q-1j*v/mass)[8:-8] if site=='core' else r[8:-8]-1j*velocity(r)/mass
   age,valid=clock(site,z,row)
   if train:
    if i==0:zero=age
    else:slopes[site]=(((age-zero)*zero).sum(0)/(zero**2).sum(0)/power[:,None]).tolist()
    continue
   ages.append(age);gates.append(valid)
   gain=1+np.array(model[site])*power[:,None]
   assert gain.min()>0
   vals=[max(worst(age/g,T)) for g in gain]
   out.append(dict(site=site,arm=i,eps=row.get('eps'),valid=valid,power=power.tolist(),raw=max(worst(age,T)),P=vals[0],U=vals[1],E=vals[2]))
   amp=.006+.004*(int(Path(name).stem.split('_')[-1])-4501)
   truthE=(.0512*np.exp(-.5)*amp)**2 if i else 0.
   out[-1].update(amp=amp,trueE=truthE,oracle=max(worst(age/(1+np.array(model[site][2])*truthE),T)))
  zero,p,m,q,n=ages
  low=(p+m)/2-zero;high=(q+n)/2-zero
  def rms(x):return float(np.sqrt(np.mean(x*x)))
  out[-1].update(group=all(gates),low=rms(low),high=rms(high),relative=rms(high-low)/max(rms(high),rms(low)),oddLow=rms((p-m)/2),oddHigh=rms((q-n)/2),projection=float((low*high).sum()/(low*low).sum()))
 return hashlib.sha256(a).hexdigest(),slopes if train else out
model={'core': [[-243.59316634863546, -219.97309269392673], [-442.9530346352334, -400.00198038157384], [-331.93289046801, -299.74693287815876]], 'sensor': [[-242.60111436299127, -216.8018087039479], [-441.14907418698306, -394.2352756414221], [-330.5810681323287, -295.4255741263208]]}
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
