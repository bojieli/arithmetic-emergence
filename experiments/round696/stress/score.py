from pathlib import Path
import numpy as np
def ratio(x):
 assert x.shape==(40001,22) and np.isfinite(x).all() and np.array_equal(x[:,0],np.arange(40001))
 a=x[30000:]
 E,S,D,H,*_,Hp,B=np.trapezoid(a[:,9:],axis=0)/10000
 I=E+Hp/3
 d=(a[-1,11]-a[0,11])/10000
 return np.array([(S-B)/I-1,(S-B-E+H+d)/I])*1e6
for name in ['main','random']:
 ref=np.loadtxt('../../round695/response/'+name+'.txt')
 print(name,'R695',ratio(ref))
 for ext in ['80','160','']:
  f=Path(name+ext+'.txt')
  if not f.exists():continue
  x=np.loadtxt(f,ndmin=2)
  if len(x)!=40001:print(f,len(x));continue
  if ext:np.testing.assert_allclose(x[:,:8],ref[:,:8],rtol=1e-7,atol=1e-8)
  print(f,'corrected and residual ppm',ratio(x),'change',ratio(x)-ratio(ref))
