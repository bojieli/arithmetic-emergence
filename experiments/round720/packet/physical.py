import numpy as np
p=np.arange(6400)/6400
scale=np.array([np.sqrt(np.mean((np.sin(10*np.pi*p)*(.5+.5*np.cos(2*np.pi*p))**18 if j%12>=9 else np.cos(4*np.pi*p))**2))*(1 if j%3==0 else 2**-.5)*(.01 if j<12 else .03) for j in range(24)])
for h in ['.05','.025','.0125','.00625']:
 b=np.fromfile('2_'+h+'.bin').reshape(4001,24,40)
 for i in (0,1):
  x=np.fromfile(str(i)+'_'+h+'.bin').reshape(b.shape)
  y=np.mean((x-b)**2,axis=2)
  print(i,h,'input normalized rms',np.sqrt(y.mean(0)/scale**2).reshape(2,-1).max(1),'peak',np.sqrt(y.max(0)/scale**2).reshape(2,-1).max(1),'max label',abs(x).max())
