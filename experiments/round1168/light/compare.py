from predict import *
sys.path.insert(0,'../../round1117/tilt')
from audit import read,worst
src,est,pred=forecast()
x,y=Path('compact/rest'),Path('compact/wide')
out=pair(x,y)
for p in [x,y]:
    assert np.max(abs(a.wave(p)['phase']-read(p)))<1e-8
    assert np.load(str(p)+'.npz')['params'][2]==.025
a.comparison(x,y)
print('R1168')
obs=test(out)
print('max from baseline, forecast',worst((src-obs)[2000:],a.s),worst((est-obs)[2000:],a.s))
print('rest/moving phase RMS errors',np.mean((pred-out)[:,2000:]**2,axis=1)**.5)
print('pointwise time extrapolation',a.windows((4*obs-src)/3))
