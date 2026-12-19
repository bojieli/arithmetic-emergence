from score import *
from scipy.interpolate import CubicSpline
for law,e in [('low',.004),('high',.008)]:
 for q in 'lmp':
  src='863/third' if q=='p' else '860/memory'
  x=np.loadtxt(f'{law}_{q}200_.04_720_2.txt').reshape(721,2,3,10)[:,0,1,6]
  ref=np.loadtxt(f'../../round{src}/isolated_{q}200_.04_1080_2.txt').reshape(1081,2,3,10)[:,0,1,6]
  t=np.arange(480,681)
  shift=1e6*np.polyfit(t,CubicSpline(ref,np.arange(1081))(x[t])-t,1)[0]
  v=measure(law,q)[:2]
  print(law,q,'rate',shift,'residuals axial volume',shift+1e6*v*v/(1+np.sqrt(1-v*v)))
