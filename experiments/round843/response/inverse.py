import numpy as np
from scipy.interpolate import CubicSpline
T=720
t=np.arange(T+1)
exec('def mode'+open('run.py').read().split('def mode')[1].split('R=np.array')[0])
A=np.load('pilot1.0_0.125.npz')['A']
def recover(x):
 p=[]
 for j in range(2):
  a=mode(A[:,j])
  ph=np.r_[0,np.cumsum(np.angle(np.sum(a[:-1].conj()*a[1:],axis=1)))]
  inv=CubicSpline(ph,t)
  p.append(inv(ph+x[j]/inv(ph,1)))
 return (p[1]-p[0])*1e6
r=np.load('planar1.0.npz')['R']
p=np.load('pulse1.0.npz')['R']
for name,x,windows in [('fast',r[:,0],[480,540]),('slow',r[:,1],[480,540]),('pulse',p[:,0]-p[:,1],[540,600])]:
 y=recover(x)
 print(name,'resummed inverse slope and endpoints',*[round(np.polyfit(t[j:],y[j:],1)[0],4) for j in windows],y.min(),y.max(),y[-1])
def primitive(t,w):
 u=np.clip(.5+t/w,0,1)
 return -.0031655*(w*u**4*(2.5+u*(-3+u))+np.maximum(t-w/2,0))
for name,x,windows,d in [('fast',r[:,2],[480,540],primitive(t-300,60)),('slow',r[:,3],[480,540],primitive(t-300,320)),('pulse',p[:,2]-p[:,3],[540,600],primitive(t-300,60)-primitive(t-420,60))]:
 ages=[]
 for j in range(2):
  a=mode(A[:,j])
  ph=np.r_[0,np.cumsum(np.angle(np.sum(a[:-1].conj()*a[1:],axis=1)))]
  inv=CubicSpline(ph,t)
  ages.append(inv(CubicSpline(t,ph)(t+d)+x[j]/inv(ph,1)))
 y=(ages[1]-ages[0])*1e6
 print(name,'isolated common phase corrected inverse',*[round(np.polyfit(t[j:],y[j:],1)[0],4) for j in windows],y.min(),y.max(),y[-1])
