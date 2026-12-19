from invert import *
from itertools import product
def pair(B,C,relax=False):
    # Mean-square distances after orthogonally projecting off all free nuisance coefficients
    y,z=B[:,0],C[:,0]
    N=np.column_stack([B[:,1:],C[:,1:]])
    uv=np.column_stack([y,z])
    p,q=(uv-N@np.linalg.lstsq(N,uv,rcond=None)[0]).T
    def diff(a,b):
        return np.linalg.norm(a-b*np.clip(a@b/(b@b),1.,1.5))*.8/np.sqrt(len(a))
    return min(diff(p,q),diff(q,p))
if __name__=='__main__':
    c=Fit()
    intervals=range(0,121,20)
    distances=[260,270,280,290]
    cols={}
    for t,D in product(intervals,distances):
        cols[t,D]=np.einsum('i,ijklm->jklm',c.weights(D),c.raw) [t:t+361,1].reshape(-1,15)
    for t,D in product(intervals,distances):
        B=cols[t,D]
        values=[]
        for dt in [-32,-16,-1,1,16,32]:
            if t+dt>120 or t+dt<0:continue
            for E in distances:
                C=np.einsum('i,ijklm->jklm',c.weights(E),c.raw[:,t+dt:t+dt+361,1:]).reshape(-1,15)
                values.append((pair(B,C),dt,E))
        v=min(values)
        print(t,D,*v)
