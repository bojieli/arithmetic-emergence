import numpy as np
def ticks(a0,a1,phase,R,spacing,gain,drift=0.):
    # Sensor emits one rate for each phase crossing. Interpolation simulates the crossing hardware.
    z=np.r_[np.arange(a0,a1,spacing),a1]
    rate=np.interp(z,phase,R)*gain*(1+drift*(2*(z-a0)/(a1-a0)-1))
    q=np.r_[0,np.cumsum(np.diff(z)*.5*(1/rate[:-1]+1/rate[1:]))]
    return np.interp(.5*q[-1],q,z)
def count(a0,a1,phase,drift=0.):
    n=np.arange(len(phase))
    lo,hi=np.interp([a0,a1],phase,n)
    s=(n-lo)/(hi-lo)
    u=s+drift*(s*s-s)
    return np.interp(.5,u,phase)
def estimate(a0,a1,b0,b1,phase,R,gain):
    e=dict(raw=(a0+a1)/2)
    for k in [1,4,8,32]:
        e['p'+str(k)]=ticks(a0,a1,phase,R,1/k,gain)
    e['driftP']=ticks(a0,a1,phase,R,1/8,gain,.005)
    e['count']=count(a0,a1,phase)
    e['driftC']=count(a0,a1,phase,.005)
    return {k:(b0+b1)/2-v for k,v in e.items()}
