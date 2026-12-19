import numpy as np
import pathlib
def load(name):
 a=np.loadtxt(name)
 assert np.isfinite(a).all() and np.all(np.diff(a[:,0])==5000) and a[0,0]==0
 e=a[:,5:8]/np.median(a[1:5,5:8],axis=0)
 return a[19:,0],np.stack([np.convolve(q,np.ones(20)/20,'valid') for q in e.T])
def interp(x,d):
 assert x[0]>=d[0][0] and x[-1]<=d[0][-1]
 return np.array([np.interp(x,d[0],v) for v in d[1]])
cases=[('boost10_.05.txt',17706302),('boost_.05.txt',27168486),('../../round657/leak/weak_1e-05_.05.txt',40407428),('../../round657/leak/weak_0_.05.txt',51059862)]
ref=load(cases[0][0]);x=np.arange(-2000000,10000001,5000)+cases[0][1]
for name,t in cases:
 d=load(name)
 z=next(iter(d[0][d[1][1]<.99]),None)
 print(pathlib.Path(name).name,'last',d[0][-1],'first smoothed',z,'forecast',t,'error %',100*(z/t-1) if z else None)
 if d[0][-1]<t+10000000 or ref[0][-1]<x[-1]: continue
 for shift in [t-cases[0][1],0]:
  gap=interp(x+shift,d)-interp(x,ref)
  print('shift',shift,'RMS',np.sqrt((gap**2).mean(1)),'max',abs(gap).max(1))
