import numpy as np
z=np.load('matched.npy')
s=np.load('slides.npy')
for i,q in enumerate('mp'):
    for j,hold in enumerate(['stripped','loaded']):
        print(q,hold,'max disagreement vs adjoint',abs(z[i,j,:,0]-s[i+1,j][:,[0,551,1104]].T).max())
        print('spans at fixed observation and fixed lag',np.ptp(z[i,j],axis=0).round(3))
