from pathlib import Path
import json,sys,numpy as np
from scipy.signal import savgol_filter
from scipy.interpolate import CubicSpline
def phase(d,col):
    signal=d[:,col]+1j*d[:,col+1]
    phi=-np.unwrap(np.angle(signal))
    assert max(abs(np.diff(phi)))<np.pi/2
    assert min(abs(signal))>1e-4*max(abs(signal))
    return phi
def check(p):
    a=np.loadtxt(p)
    meta=json.loads(p.with_suffix('.json').read_text())
    old=np.loadtxt(p.with_suffix('.dat'))
    assert a.shape==(421,116)
    err=abs(a[:,:82]-old).max()
    print(p.stem,'original max error',err)
    assert np.allclose(old,a[:,:82],rtol=1e-9,atol=1e-9)
    rest=p.with_name(p.stem.rsplit('_',2)[0]+'_0_0.triple')
    if not rest.exists():
        print('provisional use carrier rest')
        ref=np.loadtxt(rest.with_suffix('.dat'))
    else:ref=np.loadtxt(rest)
    k=meta['k']
    t=a[:,0];l=t>=210
    def fit(y):return np.polyfit(t[l],y[l],1)[0]
    def paths(q):
        return q[:,60]/q[:,31],q[:,63]/q[:,11],q[:,62]/(q[:,31]+2*q[:,32])
    X=paths(a)[0]
    for i,w in enumerate(paths(a)):
        margin=270-16-25-40-max(abs(w))
        assert margin>0
        print(['carrier','energy','combined'][i],'speed',fit(w),'aperture margin',margin)
        v=np.diff(savgol_filter(w,31,2))
        assert max(abs(v))<1
        tau=np.r_[0,np.cumsum(np.sqrt(1-v*v))]
        refcol=17*i if ref.shape[1]==116 else 0
        for j in (69,71,73):
            base=phase(ref,j+refcol); omega=fit(base)
            y=phase(a,j+17*i); y0=phase(a,j)
            pred=fit(CubicSpline(t,base)(tau))/omega
            res=fit(y)/omega-pred
            if i==0:
                if j==69:primary=res
                print(j,'residual',res)
            else:
                frozen=fit(y0)/omega-pred
                ratio=fit(y-y0)/fit(k*(X-w))
                rms=np.sqrt(np.mean((y-y0-k*(X-w))**2))
                print(j,'frozen %.8f direct %.8f shift/estimate %.5f phase rms %.6f'%(frozen,res,ratio,rms),end=' ')
                if j==69:print('pass',bool(res*primary>0 and abs(res-primary)<.5*abs(frozen-primary)))
                else:print()
for d in sys.argv[1:]:
    for p in sorted(Path(d).glob('t*.triple')):
        if '_0_0.' not in str(p):check(p)
        else:
            q=np.loadtxt(p)
            old=np.loadtxt(p.with_suffix('.dat'))
            assert np.allclose(old,q[:,:82],rtol=1e-9,atol=1e-9)
            print(p.stem,'rest difference',max(abs(phase(q,69)-phase(q,86))))
