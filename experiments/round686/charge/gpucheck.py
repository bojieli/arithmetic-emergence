from measure import *
from pathlib import Path
for tag in ['main','medium','random']:
 f=Path('../../round688/charge')/(tag+'.txt')
 if not f.exists():continue
 d=np.loadtxt(f)
 if d.shape!=(40001,22):continue
 print('case from to stride excess endpoint stress residual Bdt corrected, all ppm')
 for a,b in [(0,50),(0,500),(500,1500),(1500,4000),(5000,10000),(10000,20000),(20000,30000),(30000,35000),(35000,40000),(30000,40000)]:
    for step in ([1,2,4,5,10,50] if (a,b)==(30000,40000) else [1]):
        y=parts(d,a,b,step)
        correction=np.trapezoid(d[a:b+1:step,-1],dx=step)/(b-a)/y[0]
        print(tag,a,b,step,*np.round(1e6*np.r_[y[1:5],correction,y[4]-correction],5))
