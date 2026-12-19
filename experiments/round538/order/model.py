from pathlib import Path
import numpy as np
from scipy import sparse
exec(Path('../../round515/causal/original.py').read_text().split('def truth')[0].replace('default_rng(515)','default_rng(538)').replace('phase=4*np.pi','phase=.401+4*np.pi'))
def matrix(idx,weights):
    A=sparse.coo_matrix((-np.tile(weights,size),(np.repeat(np.arange(size),len(weights)),idx.ravel())),shape=(size,size)).tocsr()
    A+=sparse.eye(size)*sum(weights)
    return A
U=matrix(D[:,:42],b)
G=matrix(D[:,42:],g)
def acc(x):
    return -.5*x*(U@(x*x))-G@x
def vel(x,prev,h):
    return (x-prev)/h+.5*h*acc(x)
def simulate(kind,dt,length):
    x,p=initial(kind)
    assert np.max(abs(acc(x)-force(x,x[D])))<1e-12
    E0=energy(x,p)
    prev=x-dt*p+.5*dt**2*acc(x)
    history=[x[:625]]
    step=round(.05/dt)
    for j in range(round(length/dt)):
        prev,x=x,2*x-prev+dt**2*acc(x)
        if j+1==round(4/dt):
            v=vel(x,prev,dt)
            y=x
            z=x+dt*v+.5*dt**2*acc(x)
            revhist=[y[:625]]
            for a in range(j+1):
                z,y=y,2*y-z+dt**2*acc(y)
                if (a+1)%step==0:revhist.append(y[:625])
            np.savez_compressed(f'rev_{kind}_{dt}.npz',back=np.array(revhist),start=np.array(history+[x[:625]]))
            print(kind,dt,'reverse max error',np.max(abs(np.array(revhist)[::-1]-np.array(history+[x[:625]]))),flush=True)
        if (j+1)%step==0:history.append(x[:625])
    history=np.asarray(history)
    print(kind,dt,'energy rel error',energy(x,vel(x,prev,dt))/E0-1,'finite',np.isfinite(history).all(),flush=True)
    np.save(f'{kind}_{dt}.npy',history)
if __name__=='__main__':
    for dt in [.0125,.00625]:
        for kind in ['mixed','wave']:simulate(kind,dt,200)
