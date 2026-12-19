import numpy as np
from scipy.interpolate import CubicSpline
from pathlib import Path
t=np.arange(721)
def read(tag,q):
 p=Path(dict(early='.',pulse='../../round850/pulse',uniform='../../round791/uniform')[tag])
 if tag=='uniform':return np.loadtxt(Path('../../round862/reference')/f'isolated_{q}200_.04_724_2.txt').reshape(725,2,3,10)[:,0,1]
 return np.loadtxt(p/f'{tag}_{q}200_.04_720_2.txt').reshape(721,2,3,10)[:,0,1]
def age(tag,q):return CubicSpline(read('uniform',q)[:,6],np.arange(725),extrapolate=False)(read(tag,q)[:,6])
def gap(tag):return 1e6*(age(tag,'m')-age(tag,'l'))
a=gap('pulse')
f=np.loadtxt('../../round858/memory/early_trajectory.txt')[:,4]
print('predictions',f[[420,540,600,720]])
if Path('early_w200_.04_720_2.txt').exists():
 print('empty max difference',abs(read('early','w')[:601,7]-read('pulse','w')[120:,7]).max())
 b=gap('early')
 for i in [420,540]:
  s=slice(i,i+181)
  for k,z in [('observed',b),('forecast',f),('same time',a),('shifted',a[120:])]:
   if len(z)<i+181:continue
   print(i,k,np.polyfit(t[s],z[s],1)[0],np.mean((z[s]-b[s])**2)**.5)
