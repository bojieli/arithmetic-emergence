from pathlib import Path
from scipy.fft import fft,ifft,fftfreq
from scipy.interpolate import CubicSpline
from kg import *
import math
from numpy.polynomial import Polynomial as P

def leading(h,dt):
    c=np.sqrt(.95)
    z=lambda x:np.abs((x-128)/32.)
    def Z(x):
        r=np.maximum(1-z(x),0)
        return r**3*(10+r*(6*r-15))
    R=P([0,0,0,10,-15,6])
    J=64*(R*R).integ()(1)/c
    L=768;n=round(L/h)
    x=h*np.arange(-n//2,n//2)
    k=fftfreq(n,h)*2*np.pi
    # Fourier evolution of both complex modes at zero pulse amplitude.
    q0=np.exp(-.5*(x/12)**2)
    Q0=fft(q0)
    m=np.sin(np.pi*np.array([[1],[2]])/5)/np.sqrt(2)
    freq=np.hypot(c*k,m)
    def evolve(t):return Q0*(np.cos(freq*t)-1j*m/freq*np.sin(freq*t))
    E=240.
    f=evolve(E)
    q=ifft(f)[:,n//2]
    dq=ifft(Q0*(-freq*np.sin(freq*E)-1j*m*np.cos(freq*E)))[:,n//2]
    integral=np.zeros(2,complex)
    # At t outside [96/c,160/c] incoming pulses do not overlap.
    for t in np.arange(96,165,dt):
        source=2*m**2*ifft(evolve(t))*Z(t*c+x)*Z(t*c-x)
        effect=ifft(fft(source)*np.sin(freq*(E-t))/freq)
        integral+=effect[:,n//2]*dt
    return J,(integral/q).imag/(dq/q).imag

if __name__=='__main__':
    for h,dt in [(.5,.25),(.25,.125),(.125,.0625)]:
        J,K=leading(h,dt)
        print('quadrature',h,dt,'center',J,'field',K,'predicted',J+K,flush=True)
    h=.125
    with tempfile.TemporaryDirectory(dir='.') as tmp:
        exe=Path(tmp)/'weak'
        subprocess.run(['c++','-std=c++17','-O3','-march=native','kg.cpp','-o',exe],check=True)
        rest=np.load('linear/0.125_0_0.npz')['z']
        for amp in [.05,.02,.01]:
            result=np.zeros(2)
            for d in [amp,-amp]:
                for form in (0,1):
                    data=np.loadtxt(subprocess.check_output([exe,str(h),str(d),str(form)]).splitlines())
                    for k,j in enumerate((2,4)):
                        phase=lambda a:np.unwrap(np.angle(a[:,j]-1j*a[:,j+1]))
                        a=CubicSpline(phase(rest),rest[:,0])(phase(data)[960])
                        result[k]+=(1-2*form)*a/2/amp**2
            print('test',amp,'even field contribution',result,'estimated',J+result,'relative',np.abs((result-K)/(J+K)))
            if amp==.01:assert np.max(np.abs((result-K)/(J+K)))<.01
