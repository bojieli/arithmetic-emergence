"""No fit extrapolation of equal-age rigid-launch error on a held-out speed."""
from pathlib import Path
import numpy as np,sys
from scipy.interpolate import CubicSpline
from scipy.signal import butter,sosfiltfilt
sys.path.insert(0,'../../round1114/transfer')
import receiver as a
def shift(v,step):
    g=1/np.sqrt(1-v*v);k=g*v*a.m
    K2=4*np.sin(k/2)**2*(1+np.sin(k/2)**2/3)
    omega=lambda x:2/step*np.arcsin(.5*step*np.sqrt(x+a.m*a.m))
    return g*(omega(K2)-v*k)/omega(0)-1
def low(y,s):return sosfiltfilt(butter(4,.3,fs=2*np.pi/s,output='sos'),y)
def predict(root,source,step,v=.5):
    s0=np.sqrt(1-source**2)
    a.s=np.sqrt(1-v**2);a.tau=a.s*a.t
    rest='rest' if source==.3 else 'fullrest'
    x=a.wave(Path(root)/'compact'/rest)['phase']
    z=a.wave(Path(root)/'compact/axial')['phase']
    ref=a.wave(Path('../../round1116/timestep/compact/fullrest'))['phase']
    sample=lambda y,h:CubicSpline(a.t*h,low(y,h))(a.tau)
    G=(sample(z,s0)-sample(x,1)-a.m*shift(source,step)*a.tau)/source**2
    out=sample(ref,1)+v*v*G+a.m*shift(v,.05)*a.tau
    out-=out[0]
    y=a.inverse(ref,out)
    print('source',root,'shift ppm',shift(source,step)*1e6,'target shift ppm',shift(v,.05)*1e6)
    print('lab, matched, full inverse',1e6*(a.fit(out)/a.fit(ref)/a.s-1),1e6*(a.fit(out)/a.fit(np.interp(a.tau,a.t,ref))-1),1e6*((y[-1]-y[2000])/(a.tau[-1]-a.tau[2000])-1))
    print('worst',a.windows(y),a.windows(y,3000))
    return out
def allcurves():
    return [predict('../../round1114/transfer',.3,.1),predict('../../round1116/timestep',.2,.05),predict('../../round1109/isolation',.2,.1)]
if __name__=='__main__':allcurves()
