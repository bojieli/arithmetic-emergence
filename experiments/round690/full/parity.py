import numpy as np
a,p,m=[np.loadtxt(n+'_gpu.txt') for n in ('axis','plus','minus')]
b=np.loadtxt('../../round675/open/pilot.txt')
assert a.shape==p.shape==m.shape==(31,24)
print('octant vs cube',abs(a[:,:8]-b[:,:8]).max(0))
print('axis odd',a[:,17].max())
m[:,[5,22]]=m[:,[22,5]]
m[:,[8,9,10,18,19,20,21]]*=-1
print('inversion',abs(m[:,:23]-p[:,:23]).max(0))
assert np.allclose(a[:,:8],b[:,:8],atol=1e-9,rtol=1e-8)
assert np.allclose(p[:,:23],m[:,:23],atol=1e-8,rtol=1e-8)
