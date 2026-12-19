import numpy as np
for name in ['zero','one']:
 for s in ['1.25','1.5']:
  for e in ['.08','-.08']:
   a=np.loadtxt(f'{name}/phase-{s}-.125-{e}.txt')
   assert a.shape==(4801,14)
   x=a[:,1:13:2]+1j*a[:,2:13:2]
   r=abs(x).reshape(-1,3,2)
   print(name,s,e,'initial',r[0,1],'late min',r[2700:,1:].min(axis=(0,1)),'min ratio',np.min(r[2700:,1:]/r[0,1:]))
