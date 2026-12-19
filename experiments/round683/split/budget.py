import numpy as np
from pathlib import Path
def load(k):
 x=np.loadtxt(k+'.txt',skiprows=1)
 return x[(x[:,0]%10==0)&(x[:,1]==120)]
print('means at cadence 10 [30000,40000), E S Q A E50 E100 E150 mu')
for k in ['exact','local','sponge','dt','big','fixed']:
 a=load(k)
 assert a[-1,0]==41000
 m=(a[:,0]>=30000)&(a[:,0]<40000)
 print(k,*np.round(a[m,2:10].mean(0),8))
print('diagnostic differences over 30000-40000, mean E100 vs coarse median')
for k in ['exact','local','sponge','dt','big','fixed']:
 a=load(k)
 u=a[(a[:,0]>=30000)&(a[:,0]<=40000)]
 print(k,'median(500), median(10), mean(10), std(10)',*np.round([np.median(u[::50,7]),np.median(u[:,7]),np.mean(u[:,7]),np.std(u[:,7])],8))
