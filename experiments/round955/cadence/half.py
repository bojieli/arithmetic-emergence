import numpy as np
from scipy.interpolate import CubicSpline
for pair in ['pm','pp']:
 a=[]
 for dt in [.125,.0625,.02]:
  root='../../round928/matrix/' if dt==.125 else ''
  z=np.load(root+f'{pair}pilot1.0_{dt}.npz')['R'][:,0]
  t=480/.712768189823743+np.arange(40,161)
  a.append(np.polyfit(t,CubicSpline(np.arange(1081),1e6*(z[1]-z[0]).T)(t),1)[0])
 a=np.array(a)
 print(pair,'post scalar and full',a,'change ratio',(a[1]-a[0])/(a[2]-a[1]),'quadratic',(1-.25)/(.25-(.02/.125)**2))
