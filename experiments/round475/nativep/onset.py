import numpy as np,glob
from scipy.optimize import brentq
paths={1:'p13_0.9493895_0.2_160_first_4_.02.well',0:'p13_0.9493895_0.2_160_first_6.ext'}
for f in glob.glob('blend*.ext'):
    paths[float(f[5:-4])]=f
def onset(f):
    y=np.loadtxt(f,skiprows=1)
    i=np.flatnonzero(y[:,10]<y[0,10]-.001)
    return y[i[0],0] if len(i) else np.nan
t={b:onset(f) for b,f in paths.items()}
# fit using 0,1,.5 only
def lam(c):return np.log((c+1)/c)/(t[0]-t[1])
def predict(b,c):return np.inf if abs(b+c)<1.e-12 else t[1]-np.log(abs((c+b)/(c+1)))/lam(c)
c=brentq(lambda c:predict(.5,c)-t[.5],1e-8,1)
print('effective seed, exponential parameter',c,lam(c))
for b in sorted(t):print('weight, observed, predicted, residual',b,t[b],predict(b,c),t[b]-predict(b,c))
