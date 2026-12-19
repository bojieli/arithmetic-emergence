"""Post-decision check of carrier dispersion scale. No parameter adjustment."""
from score import *
for n in (2,3):
    v=n/10
    s=np.sqrt(1-v*v)
    m=a.m
    dt=.1
    def omega(k):
        l=4*np.sin(k/2)**2*(1+np.sin(k/2)**2/3)
        return 2*np.arcsin(.5*dt*np.sqrt(m*m+l))/dt
    k=v*m/s
    delta=(omega(k)-v*k)/s/omega(0)-1
    estimate=dt*dt*m*m*(s**-4-1)/24
    x=a.wave(Path('../../round1109/isolation/compact/fullrest' if n==2 else '../../round1114/transfer/compact/rest'))
    y=a.wave(Path('compact')/f'tilt{n}')
    t=a.t
    angle=x['phase']
    age=np.interp(s*t,t,angle)
    z=y['phase']
    print(n,'free discrete, first-order, actual, residual ppm',*(1e6*np.r_[delta,estimate,a.fit(z)/a.fit(age)-1,a.fit(z)/a.fit(age)-1-delta]))
