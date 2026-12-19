import numpy as np
from scipy.interpolate import CubicSpline
c=.712768189823743
def fit(y,d):
 f=CubicSpline(np.arange(y.shape[-1]),y.T)
 return np.array([np.polyfit(u,f(u),1)[0] for u in [2*d/c+i+np.arange(121) for i in [-160,40]]])
def predict(d,h):
 z=np.load(f'wave1pilot{h}.0_0.125.npz')
 r=z['R'][:,list(z['D']).index(d)]
 x=np.load(f'forecast_mixed_{d}_{h}.0_0.125.npz')['x'][:,0]
 return fit(1e6*np.vstack([r[1]-r[0],x[0]-x[1]]),d)
def age(q,d):
 k='mm' if q=='m' else 'wm'
 a=np.loadtxt(f'uniform_{k}{d}_.04_1080_2.txt').reshape(1081,2,3,10)[:,0,1,6]
 b=np.loadtxt(f'../../round860/memory/isolated_{q}200_.04_1080_2.txt').reshape(1081,2,3,10)[:,0,1,6]
 return CubicSpline(b,np.arange(1081),extrapolate=False)(a[:1073])
E=[]
for d in [240,300]:
 for h in [2,1]:
  f=predict(d,h)
  print(d,h,'pre post scalar full return',f)
 try:m=fit(1e6*(age('m',d)-age('l',d)),d)
 except FileNotFoundError:continue
 e=f[:,1]-m
 print('measured',m,'error',e,'corrected',e-f[:,2])
 E.append([e[1],e[1]-f[1,2]])
if len(E)==2:
 x,y=np.mean(np.array(E)**2,axis=0)**.5
 print('RMS before after pass',x,y,y<=x/2 and np.min(np.array(E)[:,0])>0)
