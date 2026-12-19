# Algebraic decomposition with group velocity estimated from local phases.
import numpy as np
from scipy.interpolate import PchipInterpolator
for h in (.25,.125):
 for A in (1,.0625):
    for eta in (0,.1,.25,.7):
        r,q=[np.loadtxt(f'{h}_{A}_{a}.dat') for a in (-1,eta)]
        for m in (1,2):
            j=3+6*m
            x=q[:,j]
            v=np.diff(x)[512:832]*4/np.sqrt(.95)
            w=q[1:,j+5]/np.sqrt(.95)
            w=.5*(w[512:832]+w[513:833])
            gamma=np.cosh(np.arctanh(v)-np.arctanh(w))
            ph=[np.unwrap(np.angle(a[:,j+2*m-1]-1j*a[:,j+2*m])) for a in (r,q)]
            age=PchipInterpolator(ph[0],r[:,0])(ph[1])
            inc=np.diff(age)[512:832]
            dtau=np.sqrt(1-v*v)*.25
            total=lambda a:np.r_[0,a.cumsum()]
            tau=total(dtau)
            i,k=np.where(tau[None,:]-tau[:,None]>=32)
            def ppm(a):
                y=total(a)
                return ((y[k]-y[i])/(tau[k]-tau[i])-1)*1e6
            error=ppm(inc)
            corrected=ppm(inc/gamma)
            print(h,A,eta,m,*[round(np.max(np.abs(a)),6) for a in [error,corrected,error-corrected]])
