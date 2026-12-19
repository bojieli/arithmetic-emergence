import numpy as np,sys
from scipy.interpolate import CubicSpline
from scipy.signal import savgol_filter
from scipy.integrate import cumulative_trapezoid as integ
sys.path.insert(0,'../../round943/center')
from demod import demod
def predict(s,tag,width,h,dt,base,Y,dip,curv,den0,scalar,slope,dcurv,xx):
    t=np.arange(len(base))
    ip=lambda a,b:np.sum(a[:-1].conj()*b[1:],axis=1)
    ref=ip(base,base)
    ph=np.r_[0,np.cumsum(np.angle(ref))]
    psi=np.unwrap(np.angle(base@base[0].conj()))
    p=np.linalg.norm(base,axis=1)
    ix=np.arange(880*s,960*s+1);k=np.arange(800*s,960*s+1)
    eps=.008
    mid=450*s;end=960*s+1
    def drive(u):
        z=np.zeros(len(u));g=z.copy()
        for tau,w in [(240,1),(450,-2),(660,1)]:
            v=np.clip(.5+(u-tau*s)/width,0.,1.)
            z+=w*v**3*(10+v*(-15+6*v))
            g+=30*w*v*v*(1-v)**2/width
        return z,g
    fine=np.arange(0,800*s,.02)
    bound=np.sum(np.cosh(eps*drive(fine)[0])-1)*.02*1e6
    F,g=drive(t)
    x=xx[1]
    C=Y+x[:,None]*dip+.5*x[:,None]**2*curv
    m=scalar+x*slope+.5*x*x*dcurv
    overlap=np.r_[0,np.cumsum(np.imag((ip(base,C)+ip(C,base))/ref))]*CubicSpline(ph,t)(ph,1)
    arg=np.imag((C@base[0].conj())/(base@base[0].conj()))
    age=arg*CubicSpline(psi,t)(psi,1)
    amp=(base.conj()*C).real.sum(1)/p/den0
    scalarpart=-p*m/den0**2
    aligned=-arg*CubicSpline(psi,p/den0)(psi,1)
    H=integ(amp+scalarpart+aligned,initial=0)
    xx0=demod(np.pad(x[:end],(450,0)),np.pad(ph[:end],(450,0)))[0][450:]
    v=savgol_filter(xx0,45,4,deriv=1)
    path=integ(-xx0*g[:end]-.5*v*v,initial=0)
    cost=integ(.5*(v-F[:end])**2,initial=0)
    out=np.column_stack([age[:end],H[:end],overlap[:end],path,cost,xx0/8000,integ(amp,initial=0)[:end],integ(scalarpart,initial=0)[:end],integ(aligned,initial=0)[:end]])*64
    np.savez_compressed(f'{tag}_{width}_{s}.npz',z=out,bound=bound)
