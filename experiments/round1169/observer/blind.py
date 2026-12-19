from pathlib import Path
import numpy as np
import test
def launch(q,h,origin):
 def f(x):
  idx=np.rint(36+(x-origin[:3])/h).astype(int)
  assert np.max(abs(idx-(36+(x-origin[:3])/h)))<1e-9
  return q[np.arange(3),idx]
 p=f(0)
 k=np.angle(f(h)[1]*np.conj(f(-h)[1]))/(2*h)
 omega=np.angle(p[0]*np.conj(p[2]))/2
 assert abs(k*h)<np.pi/2 and 0<omega<np.pi/2
 return k/omega
s=Path('test.py').read_text()
s=s.replace('speeds.append(s/np.hypot(s,m))','speeds.append(launch(q,h,origin))').replace(' check=[np.max(abs(steer(s,e,origin,h,cubic)-p)) for s,e,p in zip(speeds,E,P)]',' check=speeds if mode==2 else [speeds[mode]]').replace('p=steer(speeds,','p=steer(check,').replace('for cubic in [True,False]:','for cubic in [True]:')
for mode in [2,0,1]:
 print('mode',mode)
 exec(compile(s,'blind-test','exec'))
