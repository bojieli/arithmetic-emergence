"""Independent free analytical estimate for finite-width counter-rotation at rest."""
from band import *
v,q,r=raw('freer')
t=np.arange(len(q));W=70.;rho=10.;dt=.1
measured=bp(np.diff(-np.unwrap(np.angle(q)))/m,1.)
for step in [.1,0.]:
    H=m if step==0 else 2/step*np.arcsin(step*m/2)
    B=1/(m*np.sqrt(1-(step*m/2)**2))
    def env(sign):
        z=W**2+1j*sign*t*B
        j=(3/z-rho*rho/z**2)/(4*m*m)-m*m*step*step/16
        return np.exp(-1j*sign*H*t-rho*rho/(2*z))*(W**2/z)**1.5*((1-j) if sign==1 else j)
    z=env(1)+env(-1)
    rate=bp(np.diff(-np.unwrap(np.angle(z)))/m,1.)
    sl=slice(2100,7900)
    print(step,'measured model missed corr',np.std(measured[sl])*1e6,np.std(rate[sl])*1e6,np.std((measured-rate)[sl])*1e6,np.corrcoef(rate[sl],measured[sl])[0,1])
