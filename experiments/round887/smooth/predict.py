import numpy as np
def curves(folder):
 return np.stack([np.load(folder+'/'+tag+'_1.0_0.125_1100_10000_145.npz')['R'] for tag in ('weak','mixed','pure')])
for d in ['../../round858/memory','.']:
 a=curves(d)
 for i in [600,630]:
  y=(a[1:]-a[0])[:,i:721]
  print(d,i,'rates',np.polyfit(np.arange(i,721),y.T,1)[0],'age720',y[:,-1])
