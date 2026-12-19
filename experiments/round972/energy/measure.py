from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
c=.712768189823743
def estimate(path,R):
 z=np.load(path)
 r=np.arange(z['z'].shape[1])*z['h']
 t=np.arange(445,len(z['z'])+445)
 R=R/c
 interp=CubicSpline(r,z['z'],axis=1)
 ints=CubicSpline(r,z['z']*r[:,None]**2,axis=1).integrate(0,R)
 E,_,_,P,Q=ints.T[:5]
 e,j,s,_,_,J,F,*_=interp(R).T
 A=E-R**3*e/3
 B=R**4*j/3
 C=-R**2*j/3
 D=E+R**3*s/3
 x=(Q*D-P*B)/(A*D-B*C)
 v=(A*P-C*Q)/(A*D-B*C)
 q=Q/A
 def d(y):return CubicSpline(t,y)(t,1)
 check=np.array([d(E)+R**2*j,d(P)+R**2*F,d(Q)-P+R**3*J/3])/E
 vals=np.array([v,P/D,P/E,(P-C*(t-300))/D,3*P/(3*ints[:,7]+ints[:,8]),D/E,A/E,x,q,Q/E,d(x)])
 return t,vals,check
def stats(path,R,lo=480,hi=680):
 t,y,cc=estimate(path,R)
 sel=(t>=lo)&(t<=hi)
 a=y[:,sel]
 slope=np.polyfit(t[sel],a[-4:-1].T,1)[0]
 return np.r_[a[:7].mean(1),slope,a[0].std(),a[-1].mean(),np.max(abs(cc[:,sel]),axis=1)]
if __name__=='__main__':
 print('grid window R tag vboost P/D P/E vpreset P/Tkin D/E A/E slopeX slopeQ/A slopeQ/E stdV meanXdot maxErr_E_P_Q')
 for path in sorted(Path('.').glob('weak*.npz')):
  grid=path.stem[5:]
  for lo,hi in ([(480,680),(480,580),(580,680)] if grid.endswith('720') else [(720,900),(900,1072)]):
   for R in ([28,36,42] if hi-lo>150 else [36]):
    allv=[]
    for tag in ['weak','mixed','pure']:
     p=Path(f'{tag}_{grid}.npz')
     if not p.exists():continue
     v=stats(p,R,lo,hi)
     allv.append(v)
     print(grid,lo,hi,R,tag,*['%.8g'%x for x in v])
    if len(allv)==3:print(grid,lo,hi,R,'range',*['%.8g'%x for x in np.ptp(allv,axis=0)])
