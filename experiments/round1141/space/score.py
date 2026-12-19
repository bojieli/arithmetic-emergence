from forecast import *
sys.path.insert(0,'../../round1117/tilt')
from audit import read,worst
sys.path.insert(0,'../../round1126/axial')
from track import check
from scalar import initial
from scipy.interpolate import CubicSpline
from scipy.signal import butter,sosfiltfilt
def examine(path,prev,h):
    p=read(path);x=a.wave(path)
    assert x['params'][1]==.5 and x['params'][2]==.05
    assert abs(x['phase']-p).max()<1e-8
    y=a.wave(prev)
    print(path,'change nominal max by component',abs(x['nominal']-y['nominal']).max(axis=0))
    print('launch max difference',abs(x['nominal'][0]-y['nominal'][0]).max())
    print('slope change ppm',1e6*(a.fit(x['phase'])/a.fit(y['phase'])-1))
    band=butter(4,[1.5*a.m,2.5*a.m],fs=2*np.pi/h,btype='bandpass',output='sos')
    print('band rms ppm',np.std(sosfiltfilt(band,np.diff(p)/(a.m*h))[2100:7900])*1e6)
    return x,p
r,z=Path('compact/rest'),Path('compact/axial')
x,p=examine(r,ref,1.)
y,q=examine(z,mov,a.s)
a.comparison(r,z)
yr=a.inverse(x['phase'],y['phase'])
yc=a.inverse(a.wave(ref)['phase'],a.wave(mov)['phase'])
maxi=lambda z:worst(z[2000:],a.s)
print('independent max',maxi(a.inverse(p,q)-a.tau))
print('maximum age difference',max(abs(yr-yc)),'worst interval change',maxi(yr-yc))
yf=predict()
print('maximum age forecast error',max(abs(yr-yf)),'worst interval error',maxi(yr-yf))
print('pointwise extrapolation fourth order in h assuming same box',a.windows((16*yr-yc)/15)[:4])
u=a.tau[:401]
d=y['mean'][:401]-CubicSpline(a.t,x['mean'])(u)
print('scalar rel RMS',np.linalg.norm(d-initial(v,u))/np.linalg.norm(d))
check(.5,r,z)
raw=np.stack([a.wave(j)['phase'] for j in (ref,mov)])
lin=np.load('linear.npy')
exact=np.stack([x['phase'],y['phase']])-raw
print('linear full spectrum forecast error',maxi(yr-a.inverse(*(raw+lin))))
for j in (0,1):
    print('phase change measured, projected, residual RMS over t>=2000',*[np.mean(v[2000:]**2)**.5 for v in (exact[j],lin[j],exact[j]-lin[j])])
