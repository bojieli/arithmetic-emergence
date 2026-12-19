import numpy as np
from scipy.special import roots_legendre
def test(N,h):
    # incident regular static plus null wave, superposed outgoing from center
    u,w=roots_legendre(N)
    t=np.arange(900.,1100.1,5.)
    t=t[:,None,None]
    r=np.arange(56.,90.1,2.)[None,:,None]
    def prob(s,r,u):
        return -1/np.sqrt(185**2+r*r-2*185*r*u)+.00012*np.sin(.019*(s-r*u))+.02*np.sin(.093*(s-r))/r-1.2/r
    def rise(s,r,u):
        return ((r+h)*prob(s+h,r+h,u)-(r-h)*prob(s-h,r-h,u))/(2*h)
    ref=-1/185+.00012*np.sin(.019*t[:,:,0])
    sphere=(rise(t-r,r,u)@w)/2
    axis=rise(t-r,r,np.array([-1,1])).mean(axis=2)
    return np.max(abs(sphere-ref)),np.max(abs(axis-ref))
for n in [2,4,8,16,32]:
    for h in [.1,.01,.001]:
        print('order, h, max sphere & axis error',n,h,*test(n,h))
