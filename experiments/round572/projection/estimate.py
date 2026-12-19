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
        return u-v,u+v,y-self.coef[0],y
    return [invert(*obs.T) for obs in b.transpose(2,0,1)]
if __name__=='__main__':
    x=np.load('../compact/blind.npz')['raw']
    assert x.shape==(681,2,2,5)
    for k,path in [('cpu290','.'),('cpu260','../dev')]:
        c=Project(path)
        for nm,kw in [('primary',dict(band=(.75,.9),r=1)),('both',dict(band=(.75,.9))),('inner',dict(band=(.75,.9),r=0)),('all',{}),('time40',dict(r=1)),('time20',dict(r=0)),('t64',dict(t=slice(64))),('t16',dict(t=slice(16))),('eight',dict(r=0,t=slice(400,408)))]:
            for i,v in enumerate(c.solve(x,**kw)):print(k,i,nm,*v)
