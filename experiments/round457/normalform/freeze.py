import sys
sys.path.insert(0,'../../round447/harmonics')
from power import *
from scipy.linalg import eigh_tridiagonal
for profile in ['1.0','w0.391000','w0.388200','1.2']:
    d=np.load('sol'+profile+'.npz')
    for h in [.25,.125]:
        r=np.arange(h,250,h)
        Y,u=[np.array([np.interp(r,d['r'],v) for v in d[key]]).T for key in ['Y','u']]
        V=(basis.T@hess(Y,u)@basis)[:,3,3]
        e,W0=eigh_tridiagonal(2/h**2+V,np.ones(len(r)-1)*(-1/h**2),select='i',select_range=(0,4))
        src=(sources(Y,u)@basis)[:,3]*r
        s=W0.T@src
        print(profile,h,'w',d['w'],'omega',np.sqrt(e),'pred T',2*np.pi/(2*d['w']-np.sqrt(e)),'weights',np.round(s**2/(s@s),4))
