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
   for end in (4804,6004):
    s=S[(t>=1204)&(t<=end)]
    lag=2400
    def integral(f):
     y=np.vstack([np.zeros(3),np.cumsum((f[1:]+f[:-1])*.25,axis=0)])
     return (y[lag:]-y[:-lag]).ravel()
    X,Y,Z=np.eye(3)
    base=np.stack([integral(np.cross(ax,s)) for ax in [X,Y,Z]]+[integral(np.cross(X,s)*s[:,:1])],axis=1)
    dy=(s[lag:]-s[:-lag]).ravel()
    for label,idx in [('z',[2]),('fixed',[0,1,2]),('coupled',[2,3])]:
     pars=np.zeros(4)
     pars[idx]=np.linalg.lstsq(base[:,idx],dy,rcond=None)[0]
     x,y,d,c=pars
     def rhs(t,u):
      a,b,z=u;h=x+c*a
      return [y*z-d*b,d*a-h*z,h*b-y*a]
     def event(t,u):return u[0]
     event.terminal=True
     sol=solve_ivp(rhs,(end,19172),s[-1],rtol=1e-10,atol=1e-12,events=event,max_step=160)
     assert sol.success and abs(np.linalg.norm(sol.y,axis=0)-1).max()<1e-7
     H=pars[:3]@sol.y+c*sol.y[0]**2/2
     assert np.ptp(H)<1e-9
     pred=float(sol.t[-1]+24) if sol.status==1 else None
     err=abs(pred-obs)/obs if pred and obs and obs>end+24 else None
     out.append(dict(site=site,eps=row['eps'],physical=phys,end=end,model=label,params=pars.tolist(),residual=np.linalg.norm(base@pars-dy)/np.linalg.norm(dy),obs=obs,pred=pred,err=err,passed=bool(phys and err!=None and err<.1)))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
