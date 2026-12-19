import numpy as np
from scipy.interpolate import CubicSpline
from pathlib import Path
t=np.arange(721)
def read(folder,k,q,n=720):
 return np.loadtxt(Path(folder)/f'{k}_{q}200_.04_{n}_2.txt').reshape(n+1,2,3,10)[:,0]
def gap(k,j):
 def age(q):
  r=read('../../round863/third' if q=='p' else '../../round860/memory','isolated',q,1080)
  if k=='uniform':a=read('../../round791/uniform',k,'pw' if q=='p' else 'ww')
  else:
   a=read('.' if q=='p' else '../../round883/replay' if k=='replay' else '../../round891/sign',k,q)
   assert abs(a[:,:,3]).max()<.0001
  return CubicSpline(r[:,j,6],np.arange(1081),extrapolate=False)(a[:,j,6])
 return (age('p')-age('l'))*1e6
def main():
 e=abs(read('.','flip','w')[:,1,7]+np.loadtxt('trace.txt')).max()*1e6
 print('empty',e,e<1)
 for j in [1,0,2]:
  g=np.stack([gap(k,j) for k in ['uniform','replay','flip']],1)
  y=CubicSpline(t,g)(np.arange(281)+200/.712768189823743)
  y-=y[0].copy()
  rms=np.mean((y[:,1]-y[:,0])**2)**.5
  print([28,36,42][j],rms,rms<300)
  for i,b in [(0,100),(100,200),(200,280),(480,720)]:
   z=g if i==480 else y
   s,a,c=np.polyfit(t[i:b+1],z[i:b+1],1)[0]
   print(i,s,a,c,(a-c)/2,(a+c)/2,abs(s-a)<5)
if __name__=='__main__':main()
