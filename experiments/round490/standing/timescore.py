from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
x=np.loadtxt('timing.txt',skiprows=1)
t=x[:,0]
assert np.allclose(t,np.arange(len(t))*2)
obs=x[:,1:].reshape(-1,3,3)
print('start carrier omega neutral omega difference relative-phase(radians) A0/A2 coherence2 coherence0 odd_rms_fraction')
for j in range(0,int(t[-1])-1999,2000):
    mask=(t>=j)&(t<j+2000)
    time=t[mask]-j-1000
    a,b,c=obs[mask].transpose(2,0,1)
    W=np.hanning(len(time));W/=sum(W)
    def coeff(a,w):
        return 2*np.exp(1j*time*w)@(a*W[:,None])
    def measure(a):
        strength=np.linalg.norm(np.fft.rfft(W[:,None]*a,axis=0),axis=1)
        m=2*np.pi*np.fft.rfftfreq(len(time),2)
        center=m[np.argmax(strength)]
        result=minimize_scalar(lambda w:-np.linalg.norm(coeff(a,w))**2,bounds=(center-.0035,center+.0035),method='bounded',options={'xatol':1e-10})
        w=result.x
        C=coeff(a,w)
        fit=np.real(np.exp(-1j*w*time)[:,None]*C)
        coh=1-sum(W@((fit-a)**2))/sum(W@(a*a))
        return w,C,coh
    w,P,p=measure(a);u,Q,q=measure(b)
    print(j,'%.8f %.8f %+.6g %.6f %.6g %.5f %.5f %.4g'%(w,u,w-u,np.angle(np.vdot(P,Q)),np.linalg.norm(Q)/np.linalg.norm(P),p,q,np.linalg.norm(c)/np.linalg.norm(a)))
