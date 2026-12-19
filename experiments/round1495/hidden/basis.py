import numpy as np
a=np.loadtxt('carriers.txt').reshape(8,4,125)[3]
def project(a):
 x=a.reshape(-1,5,25)
 return (x-x.mean(axis=1,keepdims=True)).reshape(-1,125)
b=project(a)
b/=np.linalg.norm(b,axis=1)[:,None]
assert abs(b@b.T-np.eye(4)).max()<1e-12
assert abs(b.reshape(4,5,25).mean(axis=1)).max()<1e-12
k=np.fft.fftfreq(5)*5
for m in [1,2]:
 g=np.fft.ifft(1j*k*(abs(k)==m)*np.fft.fft(a[[0,2]].reshape(2,25,5)),axis=-1).real.reshape(2,125)
 assert abs(project(g)-project(g)@b.T@b).max()<1e-12
np.savetxt('basis.txt',b,fmt='%.17g')
