import numpy as np
for u in [0,1]:
 peaks=[]
 for d in [1,2,4,8,16]:
  a=np.loadtxt(f'shortdata/{u}_{d}')
  if d==1:np.testing.assert_allclose(a,np.loadtxt(f'checked/70_{u}_1_0.05_0')[:101],atol=1e-12)
  peaks.append(a[-1,-1])
  print(u,d,peaks[-1],max(abs(a[:,1]-a[:,4])))
 print('ratios',np.array(peaks[:-1])/peaks[1:])
