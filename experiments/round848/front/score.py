import numpy as np
from pathlib import Path
from scipy.interpolate import CubicSpline
t=np.arange(721)
def read(tag,q):
 p=Path('../../round791/uniform') if tag=='uniform' else Path('.')
 a=np.loadtxt(p/f'{tag}_{q}200_.04_720_2.txt').reshape(721,2,3,10)
 assert np.all(a[:,0,1,2]==36)
 return a[:,0,1]
def rate(a,l):
 return np.polyfit(t[l:],a[l:],1)[0]
out=[]
for tag,width in [('fast',60),('slow',320)]:
 try:
  b=read(tag,'w')[:,7]
  a=[read(tag,q) for q in ['l','m']]
 except FileNotFoundError:continue
 maxpos=max(abs(x[:,3]).max() for x in a)
 u=np.clip(.5+(t-300)/width,0,1)
 target=-.0031655*u**3*(10+u*(-15+6*u))
 print(tag,'wave error max ppm full and plateau',np.max(abs(b-target))*1e6,np.max(abs(b[480:]-target[480:]))*1e6,'maxpos',maxpos)
 assert maxpos<5.5 and abs(b[-1]+.0031655)<1e-6
 W,M=[CubicSpline(read('uniform',q)[:,6],t,extrapolate=False)(x[:,6]) for q,x in zip(['l','m'],a)]
 z=1e6*(M-W)
 assert np.isfinite(z).all()
 s=300-width//2
 print(tag,'diff age min max final',z[s:].min(),z[s:].max(),z[-1])
 out.append([rate(z,l) for l in [480,540]])
 for l in [480,540]:print(tag,l,'W M gap',rate((W-t)*1e6,l),rate((M-t)*1e6,l),rate(z,l))
if len(out)==2:
 print('reduction',1-abs(np.divide(*out[::-1])),'primary pass',out[0][0]>0 and abs(out[1][0])<=.7*out[0][0])
 print('error vs tangent',np.array(out)-[[33.4835,35.6702],[29.1519,31.2699]])
 print('error vs curvature',np.array(out)-[[33.3474,35.4151],[29.0104,31.0103]])
