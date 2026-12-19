import sys
sys.path.insert(0,'../../round1228/transverse')
from solve import *
from spectra import spectrum,c,masses
from scipy.special import roots_legendre,j0,j1
def gl(n,l=0,h=1):
 x,w=roots_legendre(n)
 return l+(x+1)*.5*(h-l),w*.5*(h-l)
def packet(i,n=44,b=22):
 m=masses[i];k,w=gl(n,0,.2);u,v=gl(b,-1,1)
 o=np.hypot(c*k,m)
 h=(np.sqrt(2/np.pi)*w*k*spectrum(i,k)/o)[:,None]*v/2
 return k[:,None]*u,k[:,None]*np.sqrt(1-u*u),o[:,None],h
def timing(i,r,n,b):
 m=masses[i];k,v,o,h=packet(i,n,b)
 dt=path(r,0)
 f=m*m/(o-c*k)-c*k
 yy=[]
 for l in range(0,len(t),128):
  sl=slice(l,l+128)
  y=np.exp(-1j*((t[sl,None,None]-128)*o+dt[sl,None,None]*f))
  yy.extend(np.sum(h*y,axis=(1,2)))
 y=np.array(yy)
 z=np.exp(-1j*(tr[:,None]-128)*o.T)@h.sum(axis=1)
 step=-np.angle(z[1:]/z[:-1].astype(complex))
 assert step.min()>0
 pp=phase(y);pp[0]=0;ps=phase(z);ps[0]=0;age=PchipInterpolator(ps,tr,extrapolate=False)(pp)
 assert np.isfinite(age).all()
 return age-t-dt,min(abs(y))/abs(y[0]),np.diff(phase(y)).min(),np.diff(phase(y)).max()
if __name__=='__main__':
 rows=[]
 for n,b in [(36,16),(48,24)]:
  for r in [.8,1.25]:
   y,z=[timing(i,r,n,b) for i in [0,1]]
   for start in [0,200]:
    rows.append(dict(nodes=n,b=b,r=r,start=start,err0=y[0][960],err1=z[0][960],amp=min(y[1],z[1]),minstep=min(y[2],z[2]),maxstep=max(y[3],z[3]),**stat(r,0,start,[y[0],z[0]])))
 save('timing',rows)
