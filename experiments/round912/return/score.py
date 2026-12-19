import numpy as np
from scipy.interpolate import CubicSpline
c=.712768189823743
def phase(path,j):return np.loadtxt(path).reshape(-1,2,3,10)[:,0,j,6]
def age(k,d,j):
 r=phase(f'../../round860/memory/isolated_{k}200_.04_1080_2.txt',j)
 f=CubicSpline(r,np.arange(len(r)),extrapolate=False)
 p='mw' if k=='m' else 'ww'
 a=f(phase(f'../../round902/roundtrip/uniform_{p}{d}_.04_1080_2.txt',j)[:1021])
 b=np.stack([f(phase(f'{R}_{p}{d}_.04_1020_2.txt',j)) for R in (48,-48)])
 return 1e6*(b-a)
for d,p in [(240,7.339),(300,4.294)]:
 for j in [1,0,2]:
  try:y=age('m',d,j)-age('l',d,j)
  except FileNotFoundError as e:print(e);break
  g=CubicSpline(np.arange(1021),y.T)
  def rate(a):
   u=np.arange(121)+a+2*d/c
   return np.polyfit(u,g(u),1)[0]
  a,b=rate(-160),rate(40)
  print(d,[28,36,42][j],'odd even pre',a,'post',b,'pass',abs(b[0]-p)<3 and max(abs(b[1]),abs(a[0]))<abs(b[0])/2)
