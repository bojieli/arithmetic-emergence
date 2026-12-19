import numpy as np
x,y=np.unravel_index(np.arange(125),(25,5))
m=np.sqrt((2-2*np.cos(2*np.pi/5))/8)
print('mass',m)
rng=np.random.default_rng(1101)
noise=.001*(rng.normal(size=(2,125)))
for kind in ['ideal','reduced','full','mixed']:
 Y=np.exp(2j*np.pi*y/5)
 if kind=='mixed':Y=(Y+np.exp(2j*np.pi*5*x/25))/np.sqrt(2)
 u=noise.copy()
 if kind=='ideal':u*=0
 if kind=='reduced':u=np.tile(noise[:,:5],25)
 np.vstack([Y.real,Y.imag,u]).tofile(kind+'.bin')
