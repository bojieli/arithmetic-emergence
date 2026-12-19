import numpy as np
from scipy.optimize import least_squares
from pathlib import Path
def odd(a,b):
    return np.stack([b.real,b.imag,(a*b).real,(a*b).imag,(a*b.conjugate()).real,(a*b.conjugate()).imag],axis=-1)
def even(a,b):
    return np.stack([np.ones_like(a.real),a.real,a.imag,abs(a)**2,abs(b)**2,(a*a).real,(a*a).imag,(b*b).real,(b*b).imag],axis=-1)
class Project:
 def __init__(self,folder='.'):
    cal=[np.load(Path(folder)/f'template{i}_0.npz') for i in range(16)]
    u=np.array([(f['left']+f['right'])/2 for f in cal])
    v=np.array([(f['right']-f['left'])/2 for f in cal])
    self.X=np.stack([f['raw'][400:1081] for f in cal],axis=-1)
    self.P=np.linalg.pinv(odd(u,v).T)
    self.Q=np.linalg.pinv(even(u,v).T)
    assert np.linalg.matrix_rank(self.P)==6 and np.linalg.matrix_rank(self.Q)==9
    self.coef=np.array([f['net'][1] for f in cal])@np.linalg.pinv(even(u,v)[:,:5].T)
 def solve(self,target,band=None,r=slice(None),t=slice(None),diff=1):
    def vec(z):
        z=z[t,r].reshape(len(z[t]),-1,2,z.shape[-1])
        x=np.diff(z,axis=0,n=diff)
        if band:
            n=len(x)
            f=np.fft.rfftfreq(n)*2*np.pi
            a=np.fft.rfft(x*np.hanning(n)[:,None,None,None],axis=0)[(f>band[0])&(f<band[1])]
            x=np.concatenate([a.real,a.imag])
        return x.reshape(-1,2,z.shape[-1])
    cal=vec(self.X);b=vec(target)
    D=cal[:,0]@self.P
    S=cal[:,1]@self.Q
    def invert(o,s):
        def resid(x):
            a,b=complex(*x[:2]),complex(*x[2:])
            return 1e7*np.r_[D@odd(a,b)-o,S@even(a,b)-s]
        x=least_squares(resid,np.zeros(4)).x
        u,v=complex(*x[:2]),complex(*x[2:])
        y=even(u,v)[:5]@self.coef
        return u-v,u+v,y-self.coef[0],y,np.linalg.norm(resid(x))/1e7
    return [invert(*obs.T) for obs in b.transpose(2,0,1)]
folders={260:'../../round572/dev',280:'.',290:'../../round572/projection'}
def estimate(x,models,**kw):
    fits={D:c.solve(x,**kw) for D,c in models.items()}
    for i in range(x.shape[-1]):
        order=sorted(fits,key=lambda D:fits[D][i][-1])
        D=order[0]
        yield (D,*fits[D][i],fits[order[1]][i][-1])
variants={'primary':{},'r20':dict(r=0),'r40':dict(r=1),'band':dict(band=(.75,.9)),'band40':dict(band=(.75,.9),r=1),'early':dict(t=slice(256)),'late':dict(t=slice(400,None)),'short':dict(t=slice(16))}
if __name__=='__main__':
    x=np.load('../compact/blind.npz')['raw']
    assert x.shape==(681,2,2,5)
    models={D:Project(path) for D,path in folders.items()}
    for nm,kw in variants.items():
        for i,v in enumerate(estimate(x,models,**kw)):print(nm,i,*v)
