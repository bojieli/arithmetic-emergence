import numpy as np
cases=np.array([13,1,14,7])
a=np.stack([np.loadtxt('../../round665/rotation/random665%02d_1e-05_.05.txt'%k) for k in cases])
assert a.shape==(4,20001,11)
e=a[:,1:,5:8].reshape(4,100,200,3).mean(2)*4*np.pi
gap=e[:2].mean(0)/e[2:].mean(0)-1
for j in (0,1,2):
 for limit in (0,.01,.05,.10):
  fails=np.flatnonzero(gap[:,j]<=limit)
  print('radius',(j+1)*50,'threshold',limit,'first end after final miss',((fails[-1]+2) if len(fails) else 1)*100000 if not len(fails) or fails[-1]<99 else None)
for k in (0,1,4,9,14,19,29,49,99):print(100000*(1+k),gap[k])
