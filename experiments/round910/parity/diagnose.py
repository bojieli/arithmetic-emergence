import numpy as np
from scipy.interpolate import CubicSpline
c=.712768189823743
for k in [0,48,-48]:
 def source(q):
  p=f'{k}_{q}w200_.04_720_2.txt' if k else f'../../round791/uniform/uniform_{q}w200_.04_720_2.txt'
  return np.loadtxt(p).reshape(721,2,3,10)[:,1,1]
 x=source('m');y=source('w')
 for lo,hi in [(40,160),(160,280),(280,400)]:
  u=np.arange(lo,hi+1)+200/c
  v=np.polyfit(u,CubicSpline(np.arange(721),np.column_stack([x[:,3],y[:,3],x[:,3]-y[:,3]]))(u)/c,1)[0]
  print(k,lo,hi,'velocities MW WW delta',v)
 for t in [300,400,500,600,720]:print(k,t,'MW WW pos,width,norm',x[t,3:6],y[t,3:6])
