import numpy as np
from bound import bound
pars,_=bound(2,.005,32,1e-8)
A,E,Q=pars[:3]
print('reference E Q',E,Q)
print('radius s0 matter energy exterior energy E/Q')
for R in 10.**(-np.arange(1,10)):
    s=np.log(R)
    w=(np.exp(2*s)+np.exp(4*s)*(np.pi/R)**2)**.5
    U=.5*R*s*s
    print(R,s,Q*w,U,w+U/Q)
