from generate import *
P=lambda s:s-s.mean(axis=1,keepdims=True)
r=rng.normal(size=(64,125))*.2
ds=rng.normal(size=r.shape)
q=.95-.5*P(r*r)
def energy(r):
 return .475*np.sum(r*r)-.125*np.sum(P(r*r)**2)
print('stationary error',abs(P(q+.5*r*r)).max())
print('full energy elimination',abs(.5*np.sum((q-.95)**2+q*r*r)-energy(r)))
for h in [1e-3,1e-4,1e-5]:
 print('directional derivative',h,(energy(r+h*ds)-energy(r-h*ds))/(2*h)-np.sum(ds*r*q))
print('q min',q.min())
# Independent rotation across left orbit z on every (x,y)
def rot(r,x):
 R=np.fft.fft(r.reshape(-1,25,5),axis=2)
 return np.fft.ifft(R*np.exp(1j*x*np.array([0,1,2,-2,-1])),axis=2).real.reshape(-1,125)
D=np.array([0,1,2,-2,-1])
G=np.fft.ifft(np.fft.fft(r.reshape(-1,25,5),axis=2)*1j*D,axis=2).real.reshape(-1,125)
S=-.25*np.sum(r*P(r*r)*G)
print('spatial torque from generator, half-angle derivative',S,(energy(rot(r,1e-5))-energy(rot(r,-1e-5)))/4e-5)
print('one-fifth shift',energy(rot(r,2*np.pi/5))-energy(r),'continuous shift',energy(rot(r,.3))-energy(r))
# Fourier coefficient: projection term drops under rotation
a=np.fft.fft(r.reshape(-1,25,5),axis=2)/5
terms=sum(a[:,:,i%5]*a[:,:,j%5]*a[:,:,k%5]*a[:,:,l%5] for i in D for j in D for k in D for l in D if i+j+k+l==5)
print('Fourier torque',25/8*np.sum(terms.imag))
assert np.isclose(25/8*np.sum(terms.imag),S)
