import numpy as np,sys
from scipy.interpolate import CubicSpline
from scipy.signal import savgol_filter
from scipy.integrate import cumulative_trapezoid as integ
sys.path.insert(0,'../../round943/center')
from demod import demod
def predict(tag,width,h,dt,base,Y,dip,curv,den0,scalar,slope,dcurv,xx):
    calculate(tag,width,h,dt,base,Y,dip,curv,den0,scalar,slope,dcurv,xx)
def calculate(tag,width,h,dt,base,Y,dip,curv,den0,scalar,slope,dcurv,xx):
    t=np.arange(len(base))
    ip=lambda a,b:np.sum(a[:-1].conj()*b[1:],axis=1)
    ref=ip(base,base)
    ph=np.r_[0,np.cumsum(np.angle(ref))]
    psi=np.unwrap(np.angle(base@base[0].conj()))
    p=np.linalg.norm(base,axis=1)
    ix=np.arange(880,961);k=np.arange(800,961)
    eps=.008
    s=0.
    def drive(u):
        z=np.zeros(len(u));g=z.copy()
        for tau,w in [(240,1),(450,-2),(660,1)]:
            v=np.clip(.5+(u-tau)/width,0.,1.)
            z+=w*v**3*(10+v*(-15+6*v))
            g+=30*w*v*v*(1-v)**2/width
        return z,g
    fine=np.arange(0,800,.02)
    bound=np.sum(np.cosh(eps*drive(fine)[0])-1)*.02*1e6
    F,g=drive(t)
    with open(f'{tag}_{width}_{h}_{dt}.txt','w') as dest:
        for R,x in zip([28,36,42],xx):
            C=Y+x[:,None]*dip+.5*x[:,None]**2*curv
            m=scalar+x*slope+.5*x*x*dcurv
            overlap=np.r_[0,np.cumsum(np.imag((ip(base,C)+ip(C,base))/ref))]*CubicSpline(ph,t)(ph,1)
            arg=np.imag((C@base[0].conj())/(base@base[0].conj()))
            age=arg*CubicSpline(psi,t)(psi,1)
            amp=(base.conj()*C).real.sum(1)/p/den0
            scalarpart=-p*m/den0**2
            aligned=-arg*CubicSpline(psi,p/den0)(psi,1)
            H=integ(amp+scalarpart+aligned,initial=0)
            xx0=demod(np.pad(x[:961],(450,0)),np.pad(ph[:961],(450,0)))[0][450:]
            v=savgol_filter(xx0,45,4,deriv=1)
            path=integ(-xx0*g[:961]-.5*v*v,initial=0)
            def mean(a):return 64*a[ix].mean()
            y=mean(overlap);a=mean(age);b=mean(H);u=mean(path)
            vals=[bound,eps*xx0[450],eps*xx0[960],eps*np.polyfit(k,xx0[k],1)[0],y,(y/bound-1)*100,np.sum(overlap[ix]*64>bound),a,b,a+.046*b,u,100*((a+.046*b)/u-1),(u-a)/b,np.polyfit(ix,64*overlap[ix],1)[0]]
            print(tag,width,R,*vals,file=dest)
