from gal import *
from scipy.integrate import cumulative_trapezoid
from incident import rest
t=np.arange(900,1101)
d=(t-t.mean())/np.sum((t-t.mean())**2)
w=cumulative_trapezoid(np.eye(len(t)),t,axis=0,initial=0).T@d
r=np.array([100,108,112])
def sample(D,M,uniform):
    y,z=calc(D,1,.05,M,shell=True,uniform=uniform)
    def delta(l):
        return (y[t[:,None]-r+l,r+l-96]-y[t[:,None]-r-l,r-l-96])/(2*l)
    return 1e6*w@((4*delta(1)-delta(2))/3),np.unwrap(np.angle(z))[t]@d
for D in [220,260,300,220]:
    if D==220 and "s0" in globals():
        import incident,quad,moving,gal
        incident.A=quad.A=moving.A=gal.A=1.674535512843172
    s0,p0=sample(D,1,True)
    s1,p1=sample(D,1,False)
    s2,p2=sample(D,4,False)
    u,delta=inc(D,np.array([0]),np.arange(22001)*.05,0)
    pred=1e6*cum(delta,dx=.05,initial=0)[::20][t]@d
    rate=rest(1,.05)
    net=1e6*(p2-p0)/rate-pred
    print('D',D,'uniform',s0,'spherical change',s1-s0,'angular change',s2-s1,'spherical residual',1e6*(p1-p0)/rate-pred,'uncorrected',net,'corrected',net-(s2-s0),flush=True)
