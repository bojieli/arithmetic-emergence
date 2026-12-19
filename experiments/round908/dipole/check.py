from predict import *
from pathlib import Path
for D,folder in [(200,'791/uniform'),(240,'811/distance'),(300,'836/forecast')]:
 def center(k):
  f=Path('../../round'+folder)/f'uniform_{k}{D}_.04_720_2.txt'
  return np.loadtxt(f).reshape(721,2,3,10)[:,1,:,3]/c
 for q,k in [('mixed','mw'),('pure','pw')][:2 if D==200 else 1]:
  y,Q,x,v=predict(q,1.,.125,D)
  dx=center(k)-center('ww')
  w=np.arange(40,161)+D/c
  print(q,D,'R28/36/42 observed and predicted source contrast')
  print('position at +160',CubicSpline(t[:721],dx)(w[-1]),CubicSpline(t,x)(w[-1]))
  print('velocity',np.polyfit(w,CubicSpline(t[:721],dx)(w),1)[0],np.polyfit(w,CubicSpline(t,x)(w),1)[0])
  z=CubicSpline(t[:721],dx)(w)-CubicSpline(t,x)(w)[:,None]
  print('RMS relative to no displacement',np.sqrt(np.mean(z*z,0)/np.mean(CubicSpline(t[:721],dx)(w)**2,0)))
