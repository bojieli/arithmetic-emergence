import numpy as np

def read(stream,signed=False):
    """Ordered-vector phase accumulation, causal at each packet."""
    phase=0.
    last=None
    for w in stream:
        norm=np.linalg.norm(w)
        assert norm>0
        if last is None:
            amp0=norm
            overlap=1.
        else:
            corr=np.vdot(last,w)/norm
            inc=np.angle(corr)
            phase+=inc if signed else inc%(2*np.pi)
            overlap=abs(corr)
        last=w/norm
        yield phase,norm/amp0,overlap

class Calibration:
    def __init__(self,rest):
        self.x=np.array([a for a,_,_ in read(rest)])
        assert (np.diff(self.x)>0).all()
    def __call__(self,phase):
        i=np.clip(np.searchsorted(self.x,phase)-1,0,len(self.x)-2)
        return i+(phase-self.x[i])/(self.x[i+1]-self.x[i])
