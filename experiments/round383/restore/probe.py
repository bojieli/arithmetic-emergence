import numpy as np, subprocess
rng=np.random.default_rng(383)
def project(q,r):
 c=np.fft.fft(q,axis=2)
 c[:,:,[k for k in range(5) if k not in (0,r,5-r)],:]=0
 return np.fft.ifft(c,axis=2).real
def check(q):
 a=np.frombuffer(subprocess.check_output(['./probe'],input=q.astype('f').tobytes()),'f').astype(float).reshape(2,2,*q.shape)
 return a[:,0],a[:,1].sum(axis=(1,2,3,4))
for r in [1,2]:
 q=project(rng.normal(size=(40,40,5,40))*.3,r)
 f,e=check(q)
 err=abs(f[1]-project(f[0],r)).max()
 print('species, relative energy difference, max absolute projected force error',r,abs(e[0]/e[1]-1),err)
 assert err<3e-6 and abs(e[0]/e[1]-1)<1e-6
q=rng.normal(size=q.shape)*.2
f,e=check(q)
for r in [1,2]:
 fc=np.fft.fft(q,axis=2)
 fc[:,:,r,:]*=np.exp(1j*.76);fc[:,:,5-r,:]*=np.exp(-1j*.76)
 _,b=check(np.fft.ifft(fc,axis=2).real)
 print('mixed state rotation, relative changes original and corrected',r,b/e-1)
 assert abs(b[1]/e[1]-1)<1e-6
d=rng.normal(size=q.shape);h=.002
v=(check(q+h*d)[1]-check(q-h*d)[1])/(2*h)
grad=-(d*f).sum(axis=(1,2,3,4))
print('mixed, finite differences and force',v,grad)
assert max(abs(v-grad)/(1+abs(grad)))<.002
