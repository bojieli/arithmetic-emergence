from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
def design(t,f):
 t=t-40000
 return np.c_[np.ones(len(t)),t/1e5,np.cos(2*np.pi*f*t),np.sin(2*np.pi*f*t)]
def fit(t,x,f=None):
 def loss(f):
    A=design(t,f)
    c=np.linalg.lstsq(A,x,rcond=None)[0]
    r=x-A@c
    return np.mean(r**2),c
 if f is None:
    frequencies=np.arange(1,601)/1e6
    best=frequencies[np.argmin([loss(y)[0] for y in frequencies])]
    f=minimize_scalar(lambda y:loss(y)[0],bounds=(best-.999e-6,best+.999e-6),method='bounded',options={'xatol':1e-14}).x
 e,c=loss(f)
 return f,1-e/np.var(x),c
def test(f):
 a=np.loadtxt(f)
 assert a.shape==(3001,9) and np.all(np.isfinite(a)) and np.array_equal(a[:,0],np.arange(3001)*50)
 t=a[800:-1,0]; x=(a[800:-1,5]/a[600,5])**2
 early=t<100000
 fr,fit1,c=fit(t,x)
 fe,fit2,_=fit(t[early],x[early])
 fl,fit3,_=fit(t[~early],x[~early])
 _,_,cf=fit(t[early],x[early],1/9421)
 rms=lambda pred:np.sqrt(np.mean((pred-x[~early])**2))
 direct=rms(design(t[~early],1/9421)@ref)
 retuned=rms(design(t[~early],1/9421)@cf)
 baseline=rms(x[early].mean())
 ratio=np.median(a[2600:3000,4:7],axis=0)/np.median(a[800:1200,4:7],axis=0)
 print(f,'periods(full,early,late)',1/fr,1/fe,1/fl,'R2',fit1,fit2,fit3,'c',c)
 print('RMS(direct,retuned,mean)',direct,retuned,baseline,'ratios',ratio,'background E100 40-150k',np.median(a[800:,2]))
 print('pass',abs(1/fr/9421-1)<.03 and fit1>=.60 and abs(1/fl/9421-1)<.05,'forecast',retuned<baseline,'apertures',all(ratio<2))
 return fr
refpath='../../round1087/angular/'
a0=np.loadtxt(refpath+'octupole.dat')
_,_,ref=fit(a0[800:-1,0],(a0[800:-1,5]/a0[600,5])**2,1/9421)
if __name__=='__main__':
 test(refpath+'octupole.dat')
 for tag in ['second','wide','sponge','fine']:
    test(tag+'.txt')
 a=np.loadtxt('second.txt')
 assert np.array_equal(a[:,0],a0[:,0])
 err=np.abs(a[:,1:4]-a0[:,1:4])
 print("Cross-build E50,100,150 counts", (err>0).sum(0), "max abs", err.max(0), "first difference", a[np.flatnonzero(err.any(1))[0],0] if np.any(err) else None)
 np.testing.assert_allclose(a[:,1:4],a0[:,1:4],rtol=0,atol=1.1e-10)
 for p in ['translation.txt',refpath+'l1_h2_dt.2_free0.txt']:
    x=np.loadtxt(p)[600:]
    assert len(x)==801
    print(p,'minimum cosine',x[:,7].min(),'late/early',np.median(x[700:800,5])/np.median(x[:100,5]))
