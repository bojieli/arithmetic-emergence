from pathlib import Path
import sys,numpy as np
from scipy.interpolate import CubicSpline
sys.path.insert(0,'../../round957/volume')
from score import center,demod,c
def measure(q,j):
 f=f'high_{q}200_.04_1080_2'
 a=np.loadtxt(f+'.txt').reshape(1081,2,3,10)
 b=np.loadtxt('../../round945/impulse/'+f.replace('1080','720')+'.txt').reshape(721,2,3,10)
 print('early max difference',q,j,abs(a[:721]-b).max())
 ref='863/third' if q=='p' else '860/memory'
 p=np.loadtxt(f'../../round{ref}/isolated_{q}200_.04_1080_2.txt').reshape(1081,2,3,10)[:,0,j,6]
 t=np.arange(1081);phase=a[:,0,j,6]
 y=CubicSpline(p,t,extrapolate=False)(phase)-t
 r=[28,36,42][j]
 vol=center(np.load(f+'.vol.npy',mmap_mode='r'),r,2)
 result=[]
 for label,x in [('axis',a[:,0,j,3]),('volume',vol)]:
  z=demod(x/c,phase)[0]
  m=[]
  for l,u in [(480,680),(900,1072)]:
   i=np.arange(l,u+1)
   v,h=np.polyfit(i,np.stack([z[i],y[i]]).T,1)[0]
   assert np.isfinite(h)
   m.append([v/.008,z[u]/.008-(u-300),1e6*h,1e6*(h+v*v/(1+np.sqrt(1-v*v)))])
  print(q,j,label,'v/e lag rate err',np.round(m,7))
  result.append(m)
 return result
if __name__=='__main__':
 for j in [1,0,2]:
  try:a=np.array([measure(q,j) for q in 'lmp'])
  except FileNotFoundError as e:print(e);continue
  s=np.ptp(a,axis=0)
  print('speed and scaled offset spread',s[:,:,:2])
  print('pass',s[0,1,0]<min(.005,s[0,0,0]/2),max(abs(a[:,0,1,0]-1))<.005,max(abs(a[:,0,1,3]))<2)
