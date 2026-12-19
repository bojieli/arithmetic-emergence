import numpy as np
from cartscore import report
for name in ['main','bare']:
 p=name+'.txt'
 a=np.loadtxt(p)
 assert np.isfinite(a).all() and a.shape[1]==21 and np.array_equal(a[:,0],np.arange(len(a)))
 b=np.loadtxt('../../round675/open/'+p)
 n=len(a[::50]);d=abs(a[::50,:8]-b[:n,:8])
 print(name,n,'matched samples, max deviations',d.max(0))
 assert np.allclose(a[::50,:8],b[:n,:8],atol=1e-8,rtol=1e-7)
 report(p)
 for l,h in [(0,50),(30000,40000)]:
  if a[-1,0]<h:continue
  e,s,q,v=np.trapezoid(a[l:h+1,[9,10,14,16]],axis=0)/(h-l)
  print('interval',l,h,'E',e,'S/E Q/E A/E',s/e,q/e,v/e)
