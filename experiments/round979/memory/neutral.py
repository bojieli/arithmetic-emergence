import sys,numpy as np
sys.path.insert(0,'../../round941/intrinsic')
from integrate import iso,record,phase
from scipy.interpolate import CubicSpline
for q in 'lmp':
 b=iso(q,0)
 t=np.arange(1081)
 try:x=np.array([record('938/triple/'+tag,q,0,1080) for tag in ['pair','inverse']])
 except FileNotFoundError:continue
 f=CubicSpline(phase(b,'project'),b.mean(1))
 a=np.array([f(phase(z,'project')) for z in x])
 d=x.mean(2)
 y=np.stack([d-b.mean(1),(d-a)/(1+a)],axis=2).mean(0)*1e6
 for l,h in [(708,788),(789,869),(870,950),(992,1072)]:
  u=t[l:h+1]
  print(q,l,'even neutral ppm vs time or matched phase',y[u].mean(0),'std',y[u].std(0))
