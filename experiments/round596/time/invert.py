import numpy as np,sys,json
from pathlib import Path
from scipy.optimize import minimize_scalar
sys.path.insert(0,'../../round583/continuous')
from ranging import *
anchors={**folders,270:'../../round583/continuous'}
class Fit(Range):
    def __init__(self):
        super().__init__(anchors)
        self.raw=[]
        for c in self.models:
            B=np.zeros((681,2,2,15))
            B[:,:,0,9:]=c.X[:,:,0]@c.P
            B[:,:,1,:9]=c.X[:,:,1]@c.Q
            self.raw.append(B)
        self.raw=np.stack(self.raw)
        self.T=np.reshape(np.diff(self.raw[:,:,:,1,0],axis=1),(len(self.d),680,2))
    def search(self,x):
        # Unrestricted prior over the 121 integer origins. Profile over gain and independent linear response coefficients.
        target=np.diff(x,axis=0).ravel()
        B=self.raw[1]
        A=np.diff(B,axis=0)
        bank=np.lib.stride_tricks.sliding_window_view(A,360,axis=0)[:121].transpose(0,4,1,2,3).reshape(121,-1,15)
        errors=[]
        for M in bank:
            q=np.linalg.lstsq(M,target,rcond=None)[0]
            errors.append(np.linalg.norm(target-M@q) if q[0]>0 else np.inf)
        return np.array(errors)
    def context(self,x,t,diff=0,r=slice(None),band=None):
        seq=self.raw[:,t:t+361,r]
        def vec(a):
            z=np.diff(a,n=diff,axis=0)
            if band:
                f=np.fft.rfftfreq(len(z))*2*np.pi
                v=np.fft.rfft(z*np.hanning(len(z)).reshape((-1,)+(1,)*(z.ndim-1)),axis=0)[(f>band[0])&(f<band[1])]
                z=np.concatenate([v.real,v.imag])
            return z
        data=vec(x[:,r]).ravel()
        y=np.stack([vec(B).reshape(len(data),15) for B in seq])
        Q,R=np.linalg.qr(np.column_stack(y),mode='reduced')
        target=Q.T@data
        bank=R.reshape(R.shape[0],len(self.d),15).transpose(1,0,2)
        return target,bank,np.linalg.norm(data-Q@target)
    def affine(self,ctx,cols=slice(None)):
        z,M,b=ctx
        def fit(q):
            A=self.weights(q)@M.reshape(len(self.d),-1)
            A=A.reshape(len(z),15)[:,cols]
            h=np.linalg.lstsq(A,z,rcond=None)[0]
            return np.hypot(np.linalg.norm(A@h-z),b),h[0]
        d=minimize_scalar(lambda q:fit(q)[0],bounds=(250,305),method='bounded').x
        err,g=fit(d)
        return d,g,err
    def invert(self,ctx,D,g):
        z,M,b=ctx
        A=np.einsum('i,ijk->jk',self.weights(D),M)
        p=least_squares(lambda x:(A@self.feat(x)-z/g)*1e7,np.zeros(4)).x
        u,v=complex(*p[:2]),complex(*p[2:])
        c=self.weights(D)@self.rate
        y=c@self.feat(p)[:5]
        return u-v,u+v,y-c[0],y
