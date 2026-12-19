import numpy as np
a=np.loadtxt('carriers.txt').reshape(8,4,125)[3]
b=a[[0,2]].reshape(2,5,25)
b=(b-b.mean(axis=1,keepdims=True)).reshape(2,125)
b/=np.linalg.norm(b,axis=1)[:,None]
assert abs(b@b.T-np.eye(2)).max()<1e-12
assert abs(b@a[[1,3]].T).max()<1e-12
k=np.fft.fftfreq(5)*5
generator=np.fft.ifft(1j*k*np.fft.fft(a[[0,2]].reshape(2,25,5),axis=-1),axis=-1).real.reshape(2,125)
assert abs(b@generator.T).max()<1e-12
assert abs(b.reshape(2,5,25).mean(axis=1)).max()<1e-12
np.savetxt('basis.txt',b,fmt='%.17g')
