import numpy as np
from scipy.interpolate import CubicSpline
from pathlib import Path
def phase(p,label,q):
 return np.loadtxt(Path(p)/f'{label}_{q}200_.04_720_2.txt').reshape(721,2,3,10)[:,0,1,6]
def age(p,q):
 a=phase('../../round791/uniform','uniform',q)
 return CubicSpline(a,np.arange(721),extrapolate=False)(phase(p,'late',q)[:720])
def ref(q):return np.load('../../round872/echo/'+q+'_1.0_0.125_1100_10000_145.npz')['R'][:720]
g=ref('pure')-ref('weak')
for i in [540,600]:
 rate=lambda x:np.polyfit(np.arange(i,720),x[i:],1)[0]
 print(i,'prediction',rate(g))
 if Path('late_l200_.04_720_2.txt').exists():
  z=(age('../../round869/third','p')-age('.','l'))*1e6
  print('observed',rate(z),'pass',abs(rate(z-g))<4)
