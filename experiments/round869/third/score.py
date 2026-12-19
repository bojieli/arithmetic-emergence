import numpy as np
from scipy.interpolate import CubicSpline
from pathlib import Path
t=np.arange(721)
def clock(folder,tag,q):
 a=np.loadtxt(Path(folder)/f'{tag}_{q}200_.04_720_2.txt').reshape(721,2,3,10)
 return a[:,0,1,6]
def age(tag,q):
 folder,label=('.',tag) if q=='p' else dict(pulse=('../../round850/pulse','pulse'),reverse=('../../round852/reverse','reverse'),weak=('../../round856/weak','negative'),opposite=('../../round856/weak','positive'),early=('../../round864/delay','early'))[tag]
 p=clock('../../round791/uniform','uniform',q)
 a=clock(folder,label,q)
 z=CubicSpline(p,t,extrapolate=False)(a[:720])
 assert np.isfinite(z).all()
 return (z-t[:720])*1e6
def gap(tag):return age(tag,'p')-age(tag,'l')
def rate(a,i):return np.polyfit(t[i:720],a[i:720],1)[0]
def forecast(tag):return np.load(f'../../round858/memory/{tag}_1.0_0.125_1100_10000_145.npz')['R']
y=forecast('pure')-forecast('weak')
for neg,pos,d in [('pulse','reverse',1),('weak','opposite',4),('early',None,1),('late',None,1)]:
 for i in [540,600]:
  target=rate(y,i)/d if pos else rate(np.loadtxt('../../round858/memory/early_trajectory.txt')[:,5],i) if neg=='early' else np.nan
  print(neg,i,'forecast',target)
  try:
   if pos:
    obs=rate((gap(neg)-gap(pos))/2,i)
    print('measured',obs,'pass',abs(obs-target)<4/d)
   elif neg=='early':print('measured',rate(gap(neg),i))
   else:print('P only',rate(age(neg,'p'),i))
  except FileNotFoundError:print('pending')
