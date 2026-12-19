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
   info=dict(arm=i,eps=row.get('eps'),launch=row.get('launch'))
   if run==1649 or i==0:
    P=avg(A.conj()*B)
    t=28+np.arange(len(P))*.5
    phase=np.unwrap(np.angle(P))
    fit=(t>=1204)&(t<=4804)
    slope,base=np.polyfit(t[fit],phase[fit],1)
    direction=np.sign(slope)
    pred=(direction*np.pi/2-base)/slope
    ids=np.flatnonzero(P.real<0)
    drops=np.flatnonzero(abs(first)<.05*abs(first[0]))
    obs=float(t[ids[0]]+24) if len(ids) else None
    drop=float(4+.5*drops[0]) if len(drops) else None
    info.update(slope=slope,reversal=obs,predicted=pred+24,relative=abs(pred+24-obs)/obs if obs else None,oppositeTime=(direction*np.pi-base)/slope,loss=drop,phaseAtLoss=float(np.interp(drop,t,phase)) if drop else None)
   else:
    theta=np.deg2rad([0,0,90,45,-45][i])
    perp=-np.sin(theta)*A-1j*np.cos(theta)*B
    fraction=avg(abs(perp)**2)/avg(abs(A)**2+abs(B)**2)
    info.update(maxPerp=fraction.max(),meanPerp=fraction.mean())
   for kind in ['both','hybrid','original']:
    z0=z.copy()
    if kind.isdigit():
     c=np.exp(-1j*np.pi*float(kind)/180)
     z0[:,0]=(c*z[:,0]+(c*(x-w)[:,0]).conj())/2
    step=np.angle(z0[1:]*z0[:-1].conj())
    norm=abs(z0)
    k={'both':2,'hybrid':1}.get(kind,0)
    step[:,:k]=vt[:,:k];norm[:,:k]=vn[:,:k]
    amp=float((norm/norm[0]).min())
    readable=bool(amp>.05 and step.min()>0 and step.max()<np.pi)
    rec=dict(site=site,kind=kind,**info,physical=phys,readable=readable,amp=amp,minStep=step.min(),coherence=co.min())
    out.append(rec)
    if not readable:continue
    p=np.vstack([np.zeros(2),np.cumsum(step,axis=0)])
    d=p[4800:]-p[2400:-2400]
    ratio=d[:,0]/d[:,1]
    T=np.arange(len(p)-2400)*.5
    t=4+1200*p/[480.413,416.719]
    angle=2*np.pi*t/periods[site]
    basis=np.stack([4800*((t-4800)/4800)**j for j in (1,2,3)]+[4800*np.sin(angle),4800*np.cos(angle)],axis=2)
    age=(basis*np.array(maps[site]).reshape(2,5)).sum(2)*1e-6
    rec.update(bound=1e6*(1-np.sqrt(ratio.min()/ratio.max())),early=max(worst(p[2400:]/(p[2384]/1192),T)),frozen=max(worst(age[2400:],T)),end=(age[-1]-age[2400]).tolist())
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
