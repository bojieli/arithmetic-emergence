import numpy as np
from analyze import analyze
t=np.arange(60001)/2
w=.07
z=np.zeros((len(t),7))
z[:,0]=2+.003*np.sin(w*t)
z[:,1]=1+.002*np.sin(w*t)
z[:,2:]=np.array([.004,-.001,.001,-.001,-.001])*w*np.cos(w*t[:,None])
r=analyze(z,z[:,0])
assert not r['flag'] and r['crossed'] and abs(r['net']-r['cubic']-r['quartic'])<1e-10
assert abs(r['core']-r['inside']-r['flux'])<1e-10
print('analytic balance',r['globalClosure'],r['coreClosure'])
bad=z.copy();bad[:,6]*=-1
r=analyze(bad,bad[:,0])
assert r['flag'] and r['coreClosure']>.9
print('reversed flux flagged',r['coreClosure'])
