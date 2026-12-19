import sys
sys.path.insert(0,'../../round1228/transverse')
from solve import *
from scipy.special import roots_legendre,j0,j1
from scipy.integrate import quad as integrate
S5=np.roll(np.eye(5),1,axis=1)
mc=np.sqrt(np.linalg.eigvalsh((np.diag(4-2*np.cos(2*np.pi*np.arange(5)/5))-S5-S5.T)/8)[0])
masses=[mass(1),mc]
def cases():
 for a in [1,0]:
  for W in [0,48,96]:yield a,W
def widths(m,W):
 w=c*np.sqrt(256/m)
 return w,W or w
def leg(n,l,b):
 z,w=roots_legendre(n);return l+(z+1)*(b-l)/2,w*(b-l)/2
def prepare(m,W,a,n=48,taper=False):
 w,v=widths(m,W)
 h=1+1j*a
 q,g=leg(n*2,0,(.8 if taper else 10*abs(h)/w))
 p,j=leg(n,0,10*abs(h)/v)
 sq=np.sqrt(2/np.pi)*w/np.sqrt(h)*np.exp(-.5*(w*q)**2/h)
 if taper:
  x,wx=leg(192,0,96)
  sq=2/np.pi*np.cos(q[:,None]*x)@(wx*(1-S(np.clip((x-72)/24,0,1)))*np.exp(-.5*h*(x/w)**2))
 sp=v*v/h*np.exp(-.5*(v*p)**2/h)
 b=m*m/(m*m+(c*p)**2)
 return p,j*p,sp,q,g*sq,b,np.sqrt(m*m+(c*q[:,None])**2+(c*p)**2)
def waveform(m,par,times,dt):
 p,j,s,q,g,b,o=par
 f=((1+m/o)/2).ravel();r=1-f
 beta=1-b
 d=(o*beta).ravel();u=(q[:,None]*beta).ravel();z=(g[:,None]*(j*s)).ravel()
 o=o.ravel()
 y=[]
 for l in range(0,len(times),48):
  T=times[l:l+48,None];e=dt[l:l+48,None]
  F=np.exp(-1j*(T*o-e*d))
  Z=np.cos(e*c*u) if np.any(e) else 1
  y.append(((F*f+np.conj(F)*r)*Z)@z)
 return np.concatenate(y)
def timing(a,W,n,taper=False):
 fs=[prepare(m,W,a,n,taper) for m in masses]
 sr=np.array([waveform(m,f,tr,np.zeros_like(tr)) for m,f in zip(masses,fs)])
 R=[PchipInterpolator(phase(z),tr,extrapolate=False) for z in sr]
 rows=[];hist={'rest':sr}
 for r in [.8,1.25]:
  dt=path(r,0);T=t+dt
  y=np.array([waveform(m,f,T,dt) for m,f in zip(masses,fs)])
  hist[str(r)]=y
  e=np.array([g(phase(z))-T for z,g in zip(y,R)])
  assert np.isfinite(e).all()
  st=np.hstack([np.diff(phase(z)) for z in [*sr,*y]])
  amp=min(abs(sr).min(),abs(y).min())
  for start in [0,200]:
   stats=stat(r,0,start,e)
   rows.append(dict(a=a,W=W,r=r,nodes=n,taper=taper,start=start,err1=e[0,960],err2=e[1,960],amp=amp,minstep=st.min(),maxstep=st.max(),signal=int(amp>.05 and st.min()>0 and st.max()<np.pi),**stats))
 return rows,hist
