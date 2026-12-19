import numpy as np
from run import profiles
for k in ('pair','reverse'):
 for d in (220,260,300):
    for dt in (.05,.1):
        y=[]
        for j in (0,1,2,-2,-1):
            with np.load(f'compact/ab_{d}_{j}_{k}_2_{dt}_1100_0.npz') as f:y.append(f['phi']-f['rest'])
        a=np.abs(np.fft.rfft(y,axis=0))[1:]*4e5
        cutoff=d-280/(1-profiles['a'][1]/d)
        print(k,d,dt,'edge',round(cutoff,2))
        for m,row in enumerate(a):
            cross=lambda z: next(iter(np.where(row>z)[0]),None)
            print('  m',m+1,'1 and 10 urad above by',cross(1),cross(10),'at t=0,20,50,100,200,400,800,1100',np.round(row[[0,20,50,100,200,400,800,1100]],4))
