from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
c=.712768189823743
def rates(y,d):
 g=CubicSpline(np.arange(y.shape[-1]),y.T)
 return np.array([np.polyfit(u,g(u),1)[0] for u in [2*d/c+i+np.arange(121) for i in [-160,40]]])
def predict(pair,d,h):
 if pair=='mw':
  z=np.load(f'../../round902/roundtrip/pilot{h}.0_0.125.npz')
  path='../../round911/transfer/forecast_mixed'
 elif pair=='mm':
  z=np.load(f'../../round920/swap/wave1pilot{h}.0_0.125.npz')
  path='../../round920/swap/forecast_mixed'
 else:
  z=np.load(f'{pair}pilot{h}.0_0.125.npz')
  path=f'forecast_{pair}'
 r=z['R'][:,list(z['D']).index(d)]
 x=np.load(f'{path}_{d}_{h}.0_0.125.npz')['x'][:,0]
 return rates(1e6*np.vstack([r[1]-r[0],x[0]-x[1]]),d)
def age(pair,d,j):
 q=pair[0];k=pair[1]
 iso='863/third' if q=='p' else '860/memory'
 b=np.loadtxt(f'../../round{iso}/isolated_{"l" if q=="w" else q}200_.04_1080_2.txt').reshape(1081,2,3,10)[:,0,j,6]
 side=int(q=='p' and k!='p')
 tag=pair[::-1] if side else pair
 folder=Path('.') if 'p' in pair else Path('../../round902/roundtrip' if k=='w' else '../../round920/swap')
 a=np.loadtxt(folder/f'uniform_{tag}{d}_.04_1080_2.txt').reshape(1081,2,3,10)
 if pair=='pp':assert abs(a[:,0,j,6]-a[:,1,j,6]).max()<1e-7
 y=CubicSpline(b,np.arange(1081),extrapolate=False)(a[:1073,side,j,6])
 assert np.isfinite(y).all()
 return y
if __name__=='__main__':
 E=[]
 for d in [240,300]:
  for k in 'pwm':
   for h in [2,1]:
    try:f=np.array([predict(q+k,d,h) for q in 'mp'])
    except FileNotFoundError:
     if h==1:raise
     continue
    print(d,k,h,'MW PW scalar full return post',f[:,1])
   for j in [1,0,2]:
    try:a,b,p=[age(q+k,d,j) for q in 'wmp']
    except FileNotFoundError:continue
    m=rates(np.stack([b-a,p-a])*1e6,d).T
    e=f[:,:,1]-m;v=e-f[:,:,2]
    print(d,k,j,'measured pre post',m,'error',e,'after',v,'PM post residual',v[1,1]-v[0,1])
    if k=='p' and j==1:E.extend(zip(e[:,1],v[:,1]))
 if len(E)==4:
  E=np.array(E);x,y=np.mean(E**2,axis=0)**.5
  print('RMS',x,y,'pass',min(E[:,0])>0 and y<x/2 and np.all(abs(E[:,1])<abs(E[:,0])))
