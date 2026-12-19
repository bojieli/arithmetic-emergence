from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
base=Path('../../round972/energy')
c=.712768189823743
def fit(p,R,w,delay=0,offset=0):
 z=np.load(p)
 r=np.arange(z['z'].shape[1])*z['h']
 t=np.arange(z['z'].shape[0])+225+w+delay+offset+70
 sel=(t>=225+w+105+delay+offset)&(t<=225+w+305+delay+offset)
 assert sel.sum()==201
 R=R/c
 inp=z['z']
 interp=CubicSpline(r,inp,axis=1)
 ints=CubicSpline(r,inp*r[:,None]**2,axis=1).integrate(0,R)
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
 def balance(y,force):
  g=CubicSpline(t,force).antiderivative()
  return (np.diff(y[sel][[0,-1]])-np.diff(g(t[sel][[0,-1]])))[0]/200/E[sel].mean()
 b=[balance(E,-R**2*j),balance(P,-R**2*F),balance(Q,P-R**3*J/3)]
 mid=225+delay+w/2
 vals=np.array([v,P/E,(P-C*(t-mid))/D,x-(t-mid),q-(t-mid),D/E,A/E])[:,sel]
 slopes=np.polyfit(t[sel],np.array([q,x])[:,sel].T,1)[0]
 return np.r_[vals[0].mean(),slopes,vals[1:].mean(1),vals[0].std(),b]
tags=['weak','mixed','pure']
def cases():
 for h,dt in [(.5,.04),(.5,.02),(1.,.04)]:
  for w in [150,300,450,600]:
   pre=base if w==150 else Path('.')
   yield 'std',h,dt,w,[pre/f'{k}_{h}_{dt}_{720 if w==150 else w}.npz' for k in tags],0,0
 for w in [150,300,450]:
  for name in ['delay','coast']:
   y=600-w
   yield name,.5,.04,w,[Path(f'{name}{k}_{w}.npz') for k in tags],y if name=='delay' else 0,0 if name=='delay' else y
if __name__=='__main__':
 print('mode h dt width R tag stress energy boost_position P/E presetV offsetX offsetQ D/E A/E stdV balanceE balanceP balanceQ')
 for name,h,dt,w,paths,delay,offset in cases():
  if not all(p.is_file() for p in paths):continue
  for R in [28,36,42]:
   a=np.array([fit(p,R,w,delay,offset) for p in paths])
   for k,u in zip(tags+['range'],[*a,np.ptp(a,axis=0)]):print(name,h,dt,w,R,k,*['%.10g'%x for x in u])
