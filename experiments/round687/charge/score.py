from pathlib import Path
import numpy as np
for n in ['main','medium','fine','half','random']:
 p=Path(('../../round682/charge/' if n=='main' else '')+n+'.txt')
 if not p.exists():continue
 x=np.loadtxt(p)
 assert x.shape[1]==21 and np.array_equal(x[:,0],np.arange(len(x))) and np.isfinite(x).all()
 print(n,'last',x[-1,0])
 if n=='random':
  b=np.loadtxt('../../round676/contrast/low.txt')
  assert np.allclose(b[:len(x[::50]),:8],x[::50,:8],rtol=1e-8,atol=1.e-9)
 if len(x)!=40001:continue
 a=x[30000:]
 e,s,d,h,p,q,j,v,u,l,neg,rr=np.trapezoid(a[:,9:],axis=0)/10000
 dd,dp=(a[-1,[11,13]]-a[0,[11,13]])/10000
 print('E',e,'S/E Q/E A/E',s/e,q/e,v/e,'stress',-h/e,'endpoint',-dd/e,'source residual',(s+h+dd-e)/e,'Gauss',(q-s-dp)/e)
