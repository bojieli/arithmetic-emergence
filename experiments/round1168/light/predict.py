from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,'../../round1114/transfer')
import receiver as a
a.s=np.sqrt(.75);a.tau=a.s*a.t
def pair(p,q):
    return np.array([a.wave(Path(j))['phase'] for j in (p,q)])
def test(z):
    x,y=z
    age=a.inverse(x,y)
    print('lab matched whole',1e6*(a.fit(y)/a.fit(x)/a.s-1),1e6*(a.fit(y)/a.fit(np.interp(a.tau,a.t,x))-1),1e6*((age[-1]-age[2000])/(6000*a.s)-1))
    print('windows',a.windows(age),a.windows(age,3000))
    return age
def forecast():
    y=pair('../../round1159/space/compact/rest','../../round1159/fast/compact/wide')
    print('R1159')
    src=test(y)
    pred=y+np.load('change.npy')
    print('forecast')
    est=test(pred)
    return src,est,pred
def generate():
    sys.path.insert(0,'../../round1116/timestep')
    from free4 import sample
    def U(dt,n):
        return np.stack([-np.unwrap(np.angle(sample(v,2/3,dt,n=1800,N=n)[1])) for v in (0,.5)])
    c=U(.025,900)-U(.05,900)
    d=U(.025,760)-U(.05,760)
    print('max quadrature change',abs(d-c).max(axis=1))
    np.save('change.npy',c)
if __name__=='__main__':
    if '--generate' in sys.argv:generate()
    else:forecast()
