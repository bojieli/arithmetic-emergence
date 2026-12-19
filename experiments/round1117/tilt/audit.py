from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.signal import butter,sosfiltfilt
def read(base):
    y=np.load(str(base)+'.npz')['nominal']
    z=np.load(str(base)+'-modes.npz')['nominal']
    np.testing.assert_array_equal(y,z[:,:5])
    q=z[:,0]+1j*z[:,1]; u=z[:,5]+1j*z[:,6]
    labels=np.exp(2j*np.pi*np.arange(5)/5)
    Y=1+z[:,4,None]+2*np.real(q[:,None]*labels+u[:,None]*labels**2)
    assert abs((Y**2).mean(axis=1)-(1+z[:,4])**2-2*(abs(q)**2+abs(u)**2)).max()<1e-12
    angle=np.r_[0,np.cumsum(np.angle(q[:-1]*q[1:].conj()))]
    assert 0<np.diff(angle).min() and np.diff(angle).max()<np.pi
    return angle
def worst(d,s):
    i=np.arange(len(d))
    K=int(np.ceil(1000/s))
    def maximize(d):
        t=i*s
        lo=0;hi=.5
        for k in range(60):
            m=.5*(lo+hi)
            r=d-t*m
            diff=r[K:]-np.minimum.accumulate(r[:-K])
            if diff.max()>0:lo=m
            else:hi=m
        return lo*1e6
    return max(maximize(d),maximize(-d))
def compare(n):
    ref=Path('../../round1109/isolation/compact' if n==2 else '../../round1114/transfer/compact')
    r=ref/('fullrest' if n==2 else 'rest')
    if not r.with_suffix('.npz').exists():print('rest pending',n);return
    p=read(r);t=np.arange(len(p))
    v=n/10;s=np.sqrt(1-v*v);u=s*t
    m=np.sqrt((1-np.cos(2*np.pi/5))/4)
    band=lambda q,h:np.std(sosfiltfilt(butter(4,[1.5*m,2.5*m],fs=2*np.pi/h,btype='bandpass',output='sos'),np.diff(q)/(m*h))[2100:7900])*1e6
    print('rest',n,'band .8 phase rms ppm',band(p,1))
    for b in [ref/'axial',Path('compact')/f'tilt{n}']:
        if not b.with_suffix('.npz').exists():continue
        q=read(b)
        age=PchipInterpolator(p,t,extrapolate=False)(q)
        assert np.isfinite(age).all()
        resid=age-u
        print(b,'inverse worst ppm',worst(resid[2000:],s),'band RMS ppm',band(q,s),'max absolute inverse age discrepancy',abs(resid).max())
if __name__=='__main__':
    for n in (2,3):compare(n)
