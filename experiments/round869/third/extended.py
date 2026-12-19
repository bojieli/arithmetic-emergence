from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
t=np.arange(721)
def ref(tag):
 return np.load(f'../../round858/memory/{tag}_1.0_0.125_1100_10000_145.npz')['R'][:721]
def phase(folder,k,q,n=720):
 return np.loadtxt(Path(folder)/f'{k}_{q}200_.04_{n}_2.txt').reshape(n+1,2,3,10)[:,0,1,6]
def age(k,q):
 r=phase('../../round863/third' if q=='p' else '../../round860/memory','isolated',q,1080)
 assert abs(r[:721]-phase('../../round791/uniform','uniform',q)).max()<1e-7
 folder,key=('.',k) if q=='p' else dict(pulse=('../../round850/pulse','pulse'),reverse=('../../round852/reverse','reverse'),weak=('../../round856/weak','negative'),opposite=('../../round856/weak','positive'),early=('../../round864/delay','early'),late=('../../round877/late','late'))[k]
 x=CubicSpline(r,np.arange(len(r)),extrapolate=False)(phase(folder,key,q))
 assert np.isfinite(x).all()
 return (x-t)*1e6
def gap(k):return age(k,'p')-age(k,'l')
for i in [540,600]:
 rate=lambda y:np.polyfit(t[i:],y[i:],1)[0]
 for k,j,m in [('pulse','reverse',1),('weak','opposite',4)]:
  a,b=gap(k),gap(j);g=(ref('pure')-ref('weak'))/m
  print(k,i,'odd even predicted pass',rate((a-b)/2),rate((a+b)/2),rate(g),abs(rate((a-b)/2-g))<4/m)
 print(i,'early late',rate(gap('early')),rate(gap('late')))
