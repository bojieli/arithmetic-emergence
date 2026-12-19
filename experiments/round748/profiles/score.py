import os
from production import *
for label in ['mixed','pure','rotor','rcompact']:
 os.chdir(label)
 for start in [60,120]:
  for h in ['.08','.04','.02']:
   for law,mode,corr in [('tour','boost',1),('uniform','boost',0),('tour','kick',1)]:
    try:
     q=one(law,mode,h,corr,start);r=one(law,'rest',h,corr,start)
    except FileNotFoundError:continue
    ratio=q[1]/r[1];pred=np.sqrt(1-q[0]**2)
    checks=[abs(ratio-pred)<.003,abs(q[0]-.5)<.02,abs(q[2]-1)<.1,abs(q[3]-1)<.1,q[4]>.95]
    print(label,start,h,law,mode,*['%.8g'%v for v in [*q,ratio,pred,ratio-pred]],''.join(str(int(t)) for t in checks))
 os.chdir('..')
