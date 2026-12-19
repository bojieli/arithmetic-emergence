import numpy as np
def get(folder):
 return np.stack([np.load(folder+'/'+tag+'_1.0_0.125_1100_10000_145.npz')['R'] for tag in ('weak','mixed','pure')])
for d in ['../../round858/memory','.']:
 y=get(d)
 for i,j in [(720,900),(900,1072),(720,1072)]:
  z=y[:,i:j+1]
  print(d,i,j,'individual',np.polyfit(np.arange(i,j+1),z.T,1)[0],'relative',np.polyfit(np.arange(i,j+1),(z[1:]-z[0]).T,1)[0],'ptp',np.ptp(z,axis=1))
