import numpy as np
from pathlib import Path
from scipy.integrate import quad
k=quad(lambda r:630/80*((160-r)/80)**4*((r-80)/80)**4/r,80,160)[0]/(8*np.pi)
for name in ['main','random']:
 f=Path(name+'.txt')
 if not f.exists():continue
 x=np.loadtxt(f)
 assert np.all(np.isfinite(x)) and x.shape[1]==22 and np.array_equal(x[:,0],np.arange(len(x)))
 ref=np.loadtxt(('../../round682/charge/' if name=='main' else '../../round687/charge/')+name+'.txt')
 idx=np.delete(np.arange(20),8)
 assert np.allclose(x[:,idx],ref[:len(x),idx],atol=1e-8,rtol=1e-7)
 print(name,'matched through',x[-1,0])
 if len(x)!=40001:continue
 a=x[30000:]
 E,S,D,H,P,Q,J,A,U,L,neg,Hp,B=np.trapezoid(a[:,9:],axis=0)/10000
 I=E+Hp/3
 delta=(a[-1,11]-a[0,11])/10000
 corrected=(S-B)/I-1
 model=(-delta-H-Hp/3)/I
 q=2*E/(1+np.sqrt(1-4*k*E))
 static=q/(E+k*q*q/3)-1
 print('E, source, inertia, Hp, Hy',E,S,I,Hp,H-Hp)
 print('raw, B-subtracted, shell and endpoint, static',S/I-1,corrected,model,static)
 print('positive and static tolerance',corrected>0 and abs(corrected-static)<.001)
