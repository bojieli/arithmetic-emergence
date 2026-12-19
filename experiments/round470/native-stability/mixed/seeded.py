import numpy as np
d=np.load('native_0.394591845_4.npz')
p=np.stack((d['X']-1,d['P']))
x=np.repeat(p[:,:,:,None,:],5,axis=3)
a=np.arange(5)*2*np.pi/5
core=.4*(p[0]@np.cos(2*a))
x[0]+=1e-6*core[:,:,None,None]*np.cos(a)[None,None,:,None]*np.cos(2*a)[None,None,None,:]
x.tofile('seed.bin')
