from pathlib import Path
import numpy as np
from scipy.signal import fftconvolve
from scipy.optimize import minimize
D=150
lags=np.arange(2*D+1)
w=lags-D
def kernel(q):
    k=np.load(f'../../round1002/restore/kernel_{q}.npz')
    b,h=k['B'][0],k['H'][0]
    t=np.arange(-800,801)/800
    p=np.polynomial.Polynomial([1,0,-1])**4
    scale=16/p(t).sum()
    g=50*scale*p.integ()(t)
    a=fftconvolve(b,p(t)*scale,mode='same')
    z=fftconvolve(np.cumsum(h[::-1])[::-1],np.diff(g,prepend=g[0])[::-1],mode='same')
    return (a+z[:len(a)])[205*16:1762*16:16]
def notch(f,d):
    c=np.cos(2*np.pi*d*f)
    h=np.zeros(len(lags))
    h[abs(w)==d]=.5/(1-c);h[D]=-c/(1-c)
    return h
def fit(x):
    X=np.lib.stride_tricks.sliding_window_view(x,2*D+1)
    Y=X-1
    C=(Y.T@Y)/(np.sum(Y[:,D]**2))
    obj=lambda h:h@(C@h)+.01*(h@h)
    jac=lambda h:2*(C@h+.01*h)
    # pair-symmetry only. Box-constrained noise gain via nonnegative positive/negative factors
    S=(abs(w[:,None])==np.arange(D+1)).astype(float)
    S/=S.sum(0)
    H=np.column_stack([S,-S])
    K=H.T@(C+.01*np.eye(len(C)))@H
    # unconstrained ridge plus singular direction projection by an L1 cap, split signed variables
    n=H.shape[1]
    start=np.r_[np.ones(D+1)/(D+1),np.zeros(D+1)]
    Q=H.sum(0)
    opt=minimize(lambda y:y@K@y,start,jac=lambda y:2*(K@y),method='SLSQP',bounds=[(0,3)]*n,constraints=[dict(type='eq',fun=lambda y:Q@y-1,jac=lambda y:Q),dict(type='ineq',fun=lambda y:3-y.sum(),jac=lambda y:-np.ones(n))],options={'maxiter':300,'ftol':1e-10})
    if not opt.success:raise RuntimeError(opt.message)
    return H@opt.x
methods=['raw','notch','positive','uniform','smooth','bounded']
def train(q):
    x=kernel(q);n=len(x)
    k=abs(np.fft.rfft(x-x.mean(),n=n*8)).argmax()
    f=k/(n*8)
    H=np.stack([np.eye(1,len(w),D)[0],notch(f,D),.5*(abs(w)==D),np.ones(len(w))/len(w),np.mean([notch(f,t)for t in range(130,151)],axis=0),fit(x)])
    print(q,'peak period',1/f,'notch center and edges',H[1,D],H[1,0],flush=True)
    assert np.max(abs(H.sum(1)-1))<1e-8 and np.max(abs(H@w))<1e-8
    resp=np.convolve(x,H[0],mode='valid')
    print('row methods, columns training error vs 1, band gain, L1, noise gain, max step gain')
    print(np.array([[np.std(np.convolve(x,h,mode='valid')-1),h@np.cos(2*np.pi*f*w),sum(abs(h)),np.linalg.norm(h),abs(np.cumsum(h)).max()]for h in H]))
    return H
if __name__=='__main__':np.savez('maps.npz',**{q:train(q)for q in 'lmp'})
