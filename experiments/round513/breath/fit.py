import numpy as np
from scipy.optimize import minimize_scalar
def fit(x,first=100,last=2100):
    t=np.arange(first,last+1);y=x[t]
    def score(w,full=False):
        X=np.stack([np.ones(len(t)),(t-t.mean())/t.ptp() if hasattr(t,'ptp') else (t-t.mean())/np.ptp(t),np.cos(t*w),np.sin(t*w)],axis=1)
        b=np.linalg.lstsq(X,y,rcond=None)[0]
        err=np.linalg.norm(X@b-y)
        if full:return (2*np.pi/w, np.linalg.norm(b[2:]),np.arctan2(b[3],b[2]),1-err**2/np.linalg.norm(y-y.mean())**2)
        return err
    grid=np.linspace(2*np.pi/4000,2*np.pi/100,400)
    i=np.argmin([score(w) for w in grid])
    res=minimize_scalar(score,bounds=(grid[max(0,i-1)],grid[min(i+1,len(grid)-1)]),method='bounded',options={'xatol':1e-11})
    return score(res.x,True)
if __name__=='__main__':
    for f in ['pure','mixed','weak']:
        d=np.load(f+'_1_0.05_400_2400_0.npz')
        for key in ['a','d']:
            T,B,phi,R2=fit(d[key]); print(f,key,'T %.3f B %.7g phi %.4f R² %.4f Tslow %.2f Tstrong %.2f'%(T,B,phi,R2,T/np.sqrt(1-.096**2),T/np.sqrt(1-.435**2)))
