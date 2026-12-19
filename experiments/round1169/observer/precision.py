exec(open("blind.py").read().split("s=Path")[0])
from pathlib import Path
import test
import numpy as np
from scipy.interpolate import PchipInterpolator
from scan import scan
s=Path('test.py').read_text().split('def run(')[0]
s=s.replace('speeds.append(s/np.hypot(s,m))','speeds.append(launch(q,h,origin)+bias)').replace('check=[np.max(abs(steer(s,e,origin,h,cubic)-p)) for s,e,p in zip(speeds,E,P)]','check=[]')
s='\n'.join(x for x in s.splitlines() if 'print(' not in x)
exec(s)
bias=0
for h,rest,mov in [(.5,['1141-rest','1147-rest'],['1141-axial','1147-wide']),(2/3,['1159-rest','1148-rest'],['1159b-wide','1148-wide'])]:
 bias=0;exact=process(rest,0,h,True)
 for bias in [-.002,-.001,-.0005,-.0002,-.0001,0,.0001,.0002,.0005,.001,.002]:
  U,b=process(mov,.5,h,True)
  for shared,(S,a) in enumerate([exact,process(rest,0,h,True)]):
   L,W=[PchipInterpolator(p,S,extrapolate=False)(q) for p,q in zip(a,b)]
   assert np.isfinite(L).all() and np.isfinite(W).all()
   print(h,bias,shared,*[round(scan(r,U,1000)['worst'],6) for r in (L,W,W-L+U)],flush=True)
