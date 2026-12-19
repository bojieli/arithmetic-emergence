import sys
sys.path.insert(0,'../../round1114/transfer')
from receiver import *
from scipy.signal import savgol_filter
def estimate(x,w):
 u=savgol_filter(x,w,2,deriv=1)
 assert max(abs(u))<1
 f=np.sqrt(1-u*u)
 return np.r_[0,np.cumsum(.5*(f[1:]+f[:-1]))]
def compare(a,b):
 x=wave(local/a);y=wave(local/b)
 X=np.load(local/(a+'-centroid.npz'));Y=np.load(local/(b+'-centroid.npz'))
 u=fit(X['center']);w=fit(Y['center'])
 g=np.sqrt((1-u*u)/(1-w*w))
 r=fit(y['phase'])/fit(x['phase'])
 c=fit(Y['phase'])/fit(X['phase'])
 shift=-fit(Y['grad']*(Y['center']-.3*t))/fit(x['phase'])/s*1e6
 print(a,b,'centroid velocities',u,w,'peak velocities',fit(x['peak']),fit(y['peak']))
 print('slope nominal gamma only, track only, both, gradient-predicted track shift',1e6*(g*r-1),1e6*(c/s-1),1e6*(g*c-1),shift,'vs',1e6*(c-r)/s)
 for window in [201,501,1001]:
  rphase=np.interp(estimate(Y['center'],window),estimate(X['center'],window),X['phase'])
  print('smoothed centroid age slope ppm',window,1e6*(fit(Y['phase'])/fit(rphase)-1))
for p in ['native']:compare('rest',p)
if (local/'axial.npz').exists():compare('rest','axial')
