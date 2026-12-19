"""Energy and intensity tracker sensitivity on R1126, replay on lower speeds."""
import sys
from pathlib import Path
sys.path.insert(0,'../../round1114/transfer')
import receiver as a
import numpy as np
from scipy.signal import savgol_filter
def elapsed(c,n):
    v=savgol_filter(c,n,2,deriv=1)
    assert max(abs(v))<1
    y=np.sqrt(1-v*v)
    return np.r_[0,np.cumsum(.5*(y[:-1]+y[1:]))]
def scan(y,p):
    worst=0
    for i in range(2000,len(y)):
        j=np.searchsorted(p,p[i]+1000)
        if j>=len(y):break
        worst=max(worst,abs((y[j:]-y[i])/(p[j:]-p[i])-1).max())
    return worst*1e6
def check(v,x,y):
    s=np.sqrt(1-v*v)
    R=a.wave(x);M=a.wave(y)
    X=np.load(str(x)+'-centroid.npz');Y=np.load(str(y)+'-centroid.npz')
    w=a.fit(Y['center'])
    g=np.sqrt((1-a.fit(X['center'])**2)/(1-w*w))
    r=a.fit(M['phase'])/a.fit(R['phase'])
    c=a.fit(Y['phase'])/a.fit(X['phase'])
    print(v,'intensity, peak and energy speeds',w,a.fit(M['peak']),np.polyfit(a.t[2000::100],Y['energy'][20:],1)[0])
    print('nominal, fitted speed only, track only, both',*[1e6*(k-1) for k in (r/s,g*r,c/s,g*c)])
    yy=a.inverse(X['phase']-X['phase'][0],Y['phase']-Y['phase'][0])
    for n in [201,501,1001]:
        ur,um=elapsed(X['center'],n),elapsed(Y['center'],n)
        rp=np.interp(um,ur,X['phase'])
        age=np.interp(yy,a.t,ur)
        print('tracking width, age slope, worst',n,1e6*(a.fit(Y['phase'])/a.fit(rp)-1),scan(age,um))
if __name__=='__main__':
    for v,root in [(.2,'../../round1116/timestep/compact'),(.3,'../../round1123/timestep/compact'),(.5,'compact')]:
        x=Path(root)/('fullrest' if v==.2 else 'rest')
        y=Path(root)/'axial'
        if v==.5:x=Path('../../round1116/timestep/compact/fullrest');y=Path('compact/axial5')
        if Path(str(y)+'-centroid.npz').exists():check(v,x,y)
