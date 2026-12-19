import numpy as np,sys
from scipy.interpolate import CubicSpline
from pathlib import Path
c=.712768189823743
print('D pair window R955_error source detector remaining')
for line in open('../../round955/cadence/latest.log'):
 d,p,w=line.split()[:3]
 old=float(line.rstrip().rstrip(']').split()[-1])
 def read(k):
  return np.load(f'{k}{d}_{sys.argv[3]}_{float(sys.argv[1])}_{float(sys.argv[2])}.npz')['x']
 try:x=(read(p)-read('w'+p[1]))*1e6
 except FileNotFoundError:continue
 t=2*int(d)/c+np.arange(40,161) if w=='post' else np.arange(900,1073)
 y=CubicSpline(np.arange(1073),x.T)(t)
 a,b=np.polyfit(t,y,1)[0]
 print(d,p,w,*[round(u,6) for u in (old,a,b,old+a+b)])
