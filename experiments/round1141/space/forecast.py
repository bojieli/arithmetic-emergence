import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,'../../round1114/transfer')
import receiver as a
v=.5
a.s=np.sqrt(1-v*v);a.tau=a.t*a.s
ref=Path('../../round1123/timestep/compact/rest')
mov=Path('../../round1126/axial/compact/axial5')
def shift(h):
    m=a.m;k=v*m/a.s;dt=.05
    X=np.sin(k*h/2)**2
    om=lambda D:2/dt*np.arcsin(dt/2*np.sqrt(m*m+D))
    return (om(4*X*(1+X/3)/h**2)-v*k)/a.s/om(0)-1
def predict():
    p,q=[a.wave(j)['phase'] for j in [ref,mov]]
    d=shift(.5)-shift(1.)
    f=q+d*a.m*a.tau
    print('coarse, fine, change ppm',1e6*shift(1),1e6*shift(.5),1e6*d)
    print('lab, matched forecast ppm',1e6*(a.fit(f)/a.fit(p)/a.s-1),1e6*(a.fit(f)/a.fit(np.interp(a.tau,a.t,p))-1))
    out=a.inverse(p,f)
    print('worst 1000,3000',a.windows(out)[:4],a.windows(out,3000)[:4])
    return out
if __name__=='__main__':predict()
