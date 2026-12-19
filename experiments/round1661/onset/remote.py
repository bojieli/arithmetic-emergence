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
def first(mask,offset=0):
 ix=np.flatnonzero(mask)
 return float((ix[0]+offset)*.5) if len(ix) else None
def readable(z):
 step=np.angle(z[1:]*z[:-1].conj())
 return [(first(abs(z[:,k])<=.05*abs(z[0,k])),first(step[:,k]<=0,1)) for k in (0,1)]
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(38401,5,388))
 data=json.loads(Path(name).read_text());out=[]
 basis=np.column_stack([proj.real,proj.imag])
 Q=np.linalg.qr(basis)[0]
 assert np.linalg.matrix_rank(basis)==4 and abs(Q.mean(0)).max()<1e-12
 for i,row in enumerate(data['rows']):
  u=a[:,i]
  q=u[:,5:9:2]+1j*u[:,6:9:2]
  v=u[:,9:13:2]+1j*u[:,10:13:2]
  x=u[:,13:].reshape(-1,3,125)[:,1]-1
  r=x@proj
  xc=x-x.mean(1,keepdims=True)
  y=xc.reshape(-1,5,25)
  def power(z):return np.convolve((z.reshape(len(z),-1)**2).sum(1),np.ones(97),'valid')
  total=power(xc)
  outside=1-power(xc@Q)/total
  transverse=power(y-y.mean(1,keepdims=True))/total
  assert outside.min()>-1e-10 and (outside-transverse).min()>-1e-10
  for site,z,start in [('core',q-1j*v/mass,0),('sensor',r[8:-8]-1j*velocity(r)/mass,8)]:
   checks=readable(z)
   checks=[[None if e is None else e+start/2 for e in c] for c in checks]
   stop=min([e for c in checks for e in c if e is not None]+[19201.])
   assert (stop>19200)==row['core' if not start else 'far']
   age,_=clock(site,z if start else z[8:-8],row)
   T=np.arange(len(age))*.5
   x1,x2=age.T
   bad=[]
   for label,e in enumerate((x1-T,x2-T,x1-x2)):
    for sign in (-1,1):
     f=sign*e-.0005*T
     ix=np.flatnonzero(f[2400:]-np.minimum.accumulate(f[:-2400])>1e-9)
     if len(ix):
      j=int(ix[0])+2400;k=int(f[:j-2399].argmin())
      bad.append([T[j]+1204,T[k]+1204,label,float(1e6*(e[j]-e[k])/(T[j]-T[k]))])
   b=min(bad) if bad else None
   t=min(stop,b[0] if b else 19200)
   out.append(dict(site=site,eps=row['eps'],timing=b,checks=checks,stop=stop,pre=bool(b and b[0]<stop),chargeFirst=float(abs(u[:int(2*t)+1,4]/u[0,4]-1).max()),chargeLoss=first(abs(u[:,4]/u[0,4]-1)>=.001),retention=row['retention'],energy=row['energy'],outside0=outside[0],outside10=first(outside>.1,96),outside50=first(outside>.5,96),transverse10=first(transverse>.1,96),maxY=transverse.max(),maxOther=outside.max()))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
