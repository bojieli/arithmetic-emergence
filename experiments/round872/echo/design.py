from pathlib import Path
import numpy as np
t=np.arange(721)
def waves(folder):
 return np.array([np.load(Path(folder)/f'{tag}_1.0_0.125_1100_10000_145.npz')['R'][:721] for tag in ['weak','mixed','pure']])
a=np.loadtxt('../../round858/memory/early_trajectory.txt')[:721,1:4].T
b=waves('../../round858/memory')
c=waves('.')
Y=np.stack([a,b,c])
def rates(t,y):return np.polyfit(t,y.T,1)[0]
for l in [540,600]:
 M=np.array([rates(t[l:],(y[1:]-y[0])[...,l:]) for y in Y])
 print(l,M)
 if l==540:
  u=np.linalg.solve(M[1:].T,-M[0])
  w=np.r_[1,u];w/=np.max(abs(w))
  print('weights',w)
  np.savetxt('weights.txt',w)
 print('pred',w@M)
z=np.einsum('i,ijt->jt',w,Y)
np.savetxt('null.txt',np.c_[t,z.T,(z[1:]-z[0]).T])
print('ages',z[:,[540,630,720]],'area',w.sum())
