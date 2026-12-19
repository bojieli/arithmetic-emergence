import numpy as np
from pathlib import Path
from scipy.signal import hilbert
m=np.sqrt((2-2*np.cos(4*np.pi/5))/8)
def phase(name,dt):
 a=np.fromfile(name).reshape(-1,10);q=a[:,5]+1j*a[:,6];p=a[:,7]+1j*a[:,8]
 return -np.unwrap(np.angle(q)),a
def score(a):
 r,x=phase('radial.bin',.1);f,y=phase('radialtime.bin',.05);s,z=phase('radialfine.bin',.1)
 for name,q in [('fine',f),('spatial',s),('fine extrap',(4*f-r)/3)]:
  slope=np.polyfit(np.arange(len(q))[2000:],q[2000:],1)[0]
  print(name,'slope',slope,'relative to coarse ppm',1e6*(slope/np.polyfit(np.arange(len(r))[2000:],r[2000:],1)[0]-1))
 print('q1/q2 late ratios',*[np.median(abs(w[6000:,0]+1j*w[6000:,1])/abs(w[6000:,5]+1j*w[6000:,6])) for w in [x,y,z]])
 print('J2 coarse hits',sum((-4*np.imag((x[6000:,5]+1j*x[6000:,6]).conj()*(x[6000:,7]+1j*x[6000:,8]))/m/(.009208151015845567**2*np.exp(-100/(140/(1+np.sqrt(5)))**2))>.1)[::100]))
score(None)
