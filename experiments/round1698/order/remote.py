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
   C=avg(A.conj()*B)
   S=np.stack([2*C.real,2*C.imag,avg(abs(A)**2-abs(B)**2)],axis=1)
   S/=np.linalg.norm(S,axis=1)[:,None]
   ids=np.flatnonzero(S[:,0]<0)
   obs=float(t[ids[0]]+24) if len(ids) else None
   from scipy.integrate import solve_ivp
   k,d=(-.99,.0003112) if site=='core' else (-.96,.0003193)
   H=S[:,2]+k*S[:,0]**2
   for center in (28,1204):
    a0=int((center-28)*2)
    s=S[a0:]
    def rhs(t,u):
     x,y,z=u
     return [-d*y,d*x*(1-2*k*z),2*d*k*x*y]
    def event(t,u):return u[0]
    event.terminal=True
    sol=solve_ivp(rhs,(center,19172),s[0],events=event,max_step=100,rtol=1e-10,atol=1e-12)
    assert sol.success and np.ptp(sol.y[2]+k*sol.y[0]**2)<1e-8
    pred=float(sol.t[-1]+24) if sol.status==1 else None
    ids=np.flatnonzero(s[:,0]*s[0,0]<=0)
    cross=float(t[ids[0]+a0]+24) if len(ids) else None
    excluded=bool(abs(H[a0])>1+1e-8)
    assert not (excluded and pred!=None)
    out.append(dict(site=site,arm=i,center=center,physical=phys,scalar=row['core'] if site=='core' else row['far'],obs=obs,cross=cross,pred=pred,excluded=excluded,refuted=excluded and cross!=None,initial=H[a0],drift=abs(H[a0:]-H[a0]).max(),minX=s[:,0].min(),maxX=s[:,0].max(),startX=s[0,0],startY=s[0,1],startZ=s[0,2],launch=row.get('launch')))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
