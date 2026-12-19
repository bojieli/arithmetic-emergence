"""One-variable contrast at common endpoints, no optimized detector selection."""
import numpy as np
from pathlib import Path
from scipy.interpolate import PchipInterpolator
def signals(p):
    x=np.load(p+'-modes.npz')['nominal']
    q=x[:,5]+1j*x[:,6]
    z=-np.unwrap(np.angle(q))
    return z-z[0],abs(q),x[:,4]
t=np.arange(8001)
cal=PchipInterpolator(signals('../../round1148/space/compact/rest')[0],t,extrapolate=False)
s=np.sqrt(.8)
def intervals(z):
    step=int(np.ceil(1000/s))
    worst=(-1,)
    ss=0;num=0
    for i in range(2000,len(t)-step):
        j=np.arange(i+step,len(t))
        e=(z[j]-z[i])/(s*(j-i))*1.e6
        k=np.argmax(abs(e))
        worst=max(worst,(abs(e[k]),i,j[k],e[k]))
        num+=len(e)
        ss+=e@e
    return worst,np.sqrt(ss/num)
def compare(lhs,rhs):
    def load(n):
        p=f'../../round{n}/heavy/compact/heavy'
        z,b,d=signals(p)
        return np.load(p+'.npz')['total'],z,cal(z),b,d,np.load(p+'-centroid.npz')['center']
    e,z,y,b,d,c=load(lhs)
    E,Z,Y,B,D,C=load(rhs)
    print(lhs,'->',rhs,'energy change ppm',1.e6*(E/e-1))
    print('max any interval abs, i, j, signed & RMS of same-pair difference',intervals(Y-y))
    print('whole elapsed change ppm',((Y[-1]-y[-1])-(Y[2000]-y[2000]))*1.e6/(s*6000))
    print('start common displacement, magnitudes',z[0],Z[0],b[0],B[0])
    for w in [slice(0,401),slice(2000,None)]:
        rms=lambda q:np.mean(q[w]**2)**.5
        print(w,'phase, relative magnitude, mean and centroid RMS',rms(Z-z),rms(B-b)/rms(b),rms(D-d),rms(C-c))
compare(1182,1194)
compare(1194,1185)
