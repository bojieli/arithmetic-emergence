import numpy as np
from glob import glob
from scipy.integrate import cumulative_simpson,simpson
print('run R start end E0 charge scalarLoss predictedChargeError remnantChargeError energyBudgetError interiorLoss angularLoss fluxBalance earlyLoss')
for f in sorted(glob('r*.dat')):
 a=np.loadtxt(f)
 if a.shape[1]!=11:continue
 x=a.reshape(1281,3,11)
 assert np.all(np.isfinite(x))
 e0=x[0,2,2]+x[0,2,4]**2/(8*np.pi*160)
 for j in range(3):
  t,r,E,D,Q,F,H,S,P,L,B=x[:,j,:].T
  def integ(x):return cumulative_simpson(x,x=t,initial=0)
  loss=integ(H**2/(4*np.pi*r**2))
  rem=E+Q**2/(8*np.pi*r)
  for t0,t1 in [(320,640),(320,480),(480,640)]:
   sl=slice(t0*2,t1*2+1)
   def avg(x):return simpson(x[sl],dx=.5)/(t1-t0)
   print(f,r[0],t0,t1,'%.10g'%e0,*['%.9g'%(z/e0) for z in [avg(Q),avg(loss),avg(Q+loss)-e0,avg(Q-rem),avg(loss+rem)-e0,avg(integ(L)),avg(integ(B)),avg(E+integ(L))-E[0],loss[600]]])
