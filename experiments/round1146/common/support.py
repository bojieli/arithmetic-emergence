"""Independent direct-site nesting and shared rest-domain comparison."""
import numpy as np
from pathlib import Path
def events(file):
 u=np.load(Path('../../round'+file+'-modes.npz'))['nominal']
 x=np.unwrap(np.arctan2(-u[:,6].astype(np.longdouble),u[:,5].astype(np.longdouble)))
 return u,x-x[0]
def check(group,rest,wide,a,b,i,j,h):
 R,p=events(rest+'/compact/rest')
 if group=='half':
  z,y=events('1147/wide/compact/rest')
  print('rest domains max mode and phase difference',float(abs(R-z).max()),float(abs(y-p).max()))
  assert max(abs(y-p))<1e-8
 M,q=events(wide+'/compact/wide')
 assert abs(i*.5/h-round(i*.5/h))<1e-8 and abs(j*.5/h-round(j*.5/h))<1e-8
 assert p[a]>q[i] and q[j]>p[b]
 assert (b-a)>=1000 and 3*(j-i)**2>=4*10**6
 D=(j-i)*np.sqrt(np.longdouble(3))/2
 bound=1e6*((b-a)-D)/((b-a)+D)
 r=int(bound)
 assert (2*(b-a)*(1000000-r))**2>3*((j-i)*(1000000+r))**2
 print(group,'rest',a,b,'inside moving',i,j,'margins, bound, conflict at 500 ppm',float(p[a]-q[i]),float(q[j]-p[b]),float(bound),float((b-a)*.9995-D*1.0005))
check('middle','1148/space','1148/space',2067,3111,2388,3592,2/3)
check('half','1138/spatial','1147/wide',2073,3118,2395,3600,.5)
check('joint','1150/wide','1150/wide',2074,3111,2396,3592,.5)
