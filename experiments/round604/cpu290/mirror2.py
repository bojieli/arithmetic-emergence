import sys
sys.path.append('../../round511/tide')
import gal2 as gal,incident,moving,quad,single
from single import np,charge,CubicSpline
from scipy.integrate import cumulative_trapezoid
tw=np.arange(900,1101)
d=(tw-tw.mean())/np.sum((tw-tw.mean())**2)
w=cumulative_trapezoid(np.eye(len(tw)),tw,axis=0,initial=0).T@d
for tag,dt in [(tag,dt) for dt in [.05] for tag in "b"]:
    q=charge(tag)
    f=np.load('../../round488/array/native_0.394591845_4.npz')
    for mod in (gal,incident,moving,quad):
        mod.X=CubicSpline(f['r'],f['X']-1)
        mod.P=CubicSpline(f['r'],f['P'])
        mod.A=q
        mod.B=charge('a')
    D=290
    rr=np.array([80,88,96])
    def sample(M,uniform):
        y,z=gal.calc(D,2,dt,M,shell=True,uniform=uniform)
        def delta(l):
            return (y[tw[:,None]-rr+l,(rr+l-76)//2]-y[tw[:,None]-rr-l,(rr-l-76)//2])/(2*l)
        return 1e6*w@((4*delta(2)-delta(4))/3),np.unwrap(np.angle(z))[tw]@d
    s0,p0=sample(1,True)
    s1,p1=sample(1,False)
    s2,p2=sample(5,False)
    u,delta=incident.inc(D,np.array([0]),np.arange(22001)*.05,0)
    pred=1e6*cumulative_trapezoid(delta,dx=.05,initial=0)[::20][tw]@d
    rate=incident.rest(2,dt)
    net=1e6*(p2-p0)/rate-pred
    print("dt",dt,'tag',tag,'D',D,'uniform',s0,'spherical change',s1-s0,'angular change',s2-s1,'spherical residual',1e6*(p1-p0)/rate-pred,'uncorrected',net,'corrected',net-(s2-s0),flush=True)
    np.savez("baseline.npz",baseline=net-(s2-s0),rate=rate)
