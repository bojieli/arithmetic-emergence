import numpy as np
from pathlib import Path
from scipy.interpolate import CubicSpline
t=np.arange(721)
def gap(k,j):
 def age(q):
  d=Path('../../round883/replay' if k=='replay' else '.')
  a=np.loadtxt(d/f'{k}_{q}200_.04_720_2.txt').reshape(721,2,3,10)[:,0,j]
  r=np.loadtxt(f'../../round860/memory/isolated_{q}200_.04_1080_2.txt').reshape(1081,2,3,10)[:,0,j]
  assert abs(a[:,3]).max()<1e-4
  return CubicSpline(r[:,6],np.arange(len(r)),extrapolate=False)(a[:,6])
 x=(age('m')-age('l'))*1e6
 y=CubicSpline(t,x)(np.arange(281)+200/.712768189823743)
 return y-y[0]
for j in [1,0,2]:
 a,b=gap('replay',j),gap('flip',j)
 for i,k,f,src in [(0,100,-10.964,-10.548),(100,200,4.380,1.940),(200,280,28.516,27.845)]:
  u,v=np.polyfit(t[i:k+1],np.stack([a,b],1)[i:k+1],1)[0]
  o,e=(u-v)/2,(u+v)/2
  print([28,36,42][j],i,src,u,v,o,e,f,abs(o-f)<4,abs(e)<2)
