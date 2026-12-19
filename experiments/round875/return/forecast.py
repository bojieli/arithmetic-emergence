import numpy as np
t=np.arange(721)
z=np.loadtxt('../../round858/memory/early_trajectory.txt')[:721,4]
def get(tag):return np.load('../../round872/echo/'+tag+'_1.0_0.125_1100_10000_145.npz')['R'][:721]
z=z-get('mixed')+get('weak')
np.savetxt('forecast.txt',np.c_[t,z])
for i in [540,600]:
 print(i,np.polyfit(t[i:],z[i:],1)[0],z[i],z[-1])
