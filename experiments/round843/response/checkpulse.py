import numpy as np
from scipy.interpolate import CubicSpline
from pathlib import Path
t=np.arange(721)
def clock(root,tag,q):
 z=np.loadtxt(root/f'{tag}_{q}200_.04_720_2.txt')
 return z[(z[:,1]==0)&(z[:,2]==36),6]
def observation(root,tag):
 def age(q):return CubicSpline(clock(Path('../../round791/uniform'),'uniform',q),t,extrapolate=False)(clock(root,tag,q))
 return 1e6*(age('m')-age('l'))
x=np.load('planar1.0.npz')['R'];p=np.load('pulse1.0.npz')['R']
for tag,y,a in [('fast',x[:,2],480),('slow',x[:,3],480),('pulse',p[:,2]-p[:,3],540)]:
 root=Path('../../round848/front') if tag!='pulse' else Path('../../round850/pulse')
 try:u=observation(root,tag)
 except FileNotFoundError:continue
 g=1e6*(y[1]-y[0])
 for b in [0,a,a+60]:
  s=slice(b,None)
  print(tag,b,'slope obs,pred',*[round(float(np.polyfit(t[s],z[s],1)[0]),4) for z in [u,g]],'RMS err,zero',*[round(float(np.mean(z[s]**2)**.5),1) for z in [g-u,u]])
