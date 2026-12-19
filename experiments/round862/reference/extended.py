import numpy as np
from scipy.interpolate import CubicSpline
from pathlib import Path
def age_extended(q,x,a,end):
 if end==720:
  y=np.loadtxt(Path('../../round862/reference')/f'isolated_{q}200_.04_724_2.txt').reshape(725,2,3,10)[:,0]
  err=abs(y[:721,:,6]-x[:,:,6]).max()
  assert err<1e-7
  print(q,'reference phase max',err)
  x=np.concatenate([x,y[721:]])
 return np.array([CubicSpline(x[:,i,6],np.arange(len(x)),extrapolate=False)(a[:end+1,i,6]) for i in range(3)])
