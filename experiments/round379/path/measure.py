import json,numpy as np
from pathlib import Path
from scipy.signal import savgol_filter
from scipy.interpolate import CubicSpline
def phase(a):return -np.unwrap(np.angle(a[:,69]+1j*a[:,70]))
def check(p):
    j=json.loads(p.read_text());k=j['k']
    a=np.loadtxt(p.with_suffix('.dat'))
    rest=np.loadtxt(str(p).rsplit('_',2)[0]+'_0_0.dat')
    t=a[:,0]; n=len(t)//2
    def slope(y):return np.polyfit(t[n:],y[n:],1)[0]
    omega=slope(phase(rest))
    def prediction(w):
        v=np.diff(savgol_filter(w,31,2))
        assert np.max(abs(v))<1
        tau=np.r_[0,np.cumsum(np.sqrt(1-v*v))]
        return slope(CubicSpline(t,phase(rest))(tau))/omega
    A=a[:,31];B=a[:,32]
    X=a[:,60]/A;Y=a[:,63]/a[:,11];Z=a[:,62]/(A+2*B)
    f=2*B/(A+2*B)
    dx=X-(a[:,62]-a[:,60])/(2*B)
    mid=lambda x:(x[1:]+x[:-1])/2
    part=lambda x,y:slope(np.r_[0,np.cumsum(mid(x)*np.diff(y))])
    weights=part(dx,f); drift=part(f,dx)
    assert abs(slope(X-Z)-weights-drift)<1e-10
    print(j['name'],'k',k,'rest',omega)
    print('v gap, harmonic drift, weight change, remainder, max |X-Y| late',slope(X-Y),drift,weights,slope(Z-Y),max(abs(X[n:]-Y[n:])))
    r=slope(phase(a))/omega-prediction(X)
    for name,w in [('combined',Z),('energy',Y)]:
        un=slope(phase(a))/omega-prediction(w)
        shift=k*slope(X-w)/omega
        values=[un+shift*l for l in [.8,1,1.2]]
        print(name,'original, path only, corrected .8 1 1.2',r,un,*values,'pass',np.sign(r)==np.sign(values[1]) and abs(values[1]-r)<abs(un-r)/2)
for p in sorted(Path('.').glob('t*.json')):
    if '_0_0.' not in str(p) and '_12_' in str(p):check(p)
