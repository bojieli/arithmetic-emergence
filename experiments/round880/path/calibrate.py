from score import *
from scipy.interpolate import make_interp_spline
def modes(path):
 return np.load(str(path)+'.npy')[:,1].reshape(-1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
def angle(a):return np.r_[0,np.cumsum(np.angle(np.sum(a[:-1].conj()*a[1:],axis=1)))]
def remap(z,q,w,k):
 t0=np.arange(len(z))
 d=make_interp_spline(t0,z*np.exp(-1j*w*t0[:,None]),k=k)(q)
 return d*np.exp(1j*w*q[:,None])
def audit(case,q):
 iso=modes(paths('round862/reference','isolated',q,724))
 omega=.4
 ref=angle(iso)
 obs=[]
 for sig,i in [(1,0),(-1,2)]:
  m=modes(paths(*profiles[case][i:i+2],q))
  z=angle(m)
  times=t+point(case,sig)[1]
  aa=CubicSpline(ref,np.arange(len(ref)))(z)-times
  vals={'raw':aa}
  for k in (3,7,11,15):
   mm=remap(iso,times,omega,k)
   g=angle(mm)
   vals['phase'+str(k)]=(z-g)/np.gradient(ref[:721])
   vals['overlap'+str(k)]=np.angle(np.sum(mm.conj()*m,1))/np.gradient(ref[:721])
   vals['fake'+str(k)]=CubicSpline(ref,np.arange(len(ref)))(g)-times
  obs.append(vals)
 print(case,q,'ages above point, mean and slope 540-720 in microtime and ppm')
 for s in ('odd','even','plus','minus'):
  for name in obs[0]:
   v=parity([a[name] for a in obs],s)*1e6
   print(s,name,*np.round([v[540:].mean(),slopes(v,540),v[540:].std(),v[600:].mean(),v[-1],np.sum(v[540:]>0)],4))
if __name__=='__main__':
 for case in profiles:
  for q in ['l','m']:
   try:audit(case,q)
   except FileNotFoundError:continue
