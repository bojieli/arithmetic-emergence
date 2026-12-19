from finish import setup
import mixed,numpy as np
from scipy.interpolate import CubicSpline
import sys
h=float(sys.argv[1]);source=np.load('cross0.396_0.5.npz');r=np.arange(h/2,240,h)
x=CubicSpline(source['r'],source['A'])(r)
for w in [.396,.39635,.397,.398,.39815,.399,.4]:
    x=mixed.solve(x,r,w,h,4)
    if x is None:break
    name=f'track{h}_{w}.npz'
    np.savez(name,A=x,w=w,r=r)
    setup(name,-1)
