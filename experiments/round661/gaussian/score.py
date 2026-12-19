import numpy as np
f='gaussian_1e-05_.05.txt'
a=np.loadtxt(f);b=np.loadtxt('../../round654/formation/'+f)[::10]
n=min(len(a),len(b))
assert np.array_equal(a[:n],b[:n])
t=a[:,0];e=a[:,6]/np.median(a[6:9,6]);z=np.convolve(e,np.ones(20)/20,'valid')
print(t[-1],n,'shared samples',z[-1],next(iter(t[19:][(t[19:]>1e5)&(z<.9)]),None))
