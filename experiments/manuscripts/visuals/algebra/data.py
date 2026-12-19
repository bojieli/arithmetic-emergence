"""Linearized response for a local initial unit velocity, recovered at each detector."""
from pathlib import Path
import numpy as np
from itertools import product
here=Path(__file__).resolve().parent
def responses():
    V=np.array(list(product(range(5),repeat=3)))
    x,y,z=V.T
    M=4*np.eye(125)
    for a,b in [(1,0),(-1,0),(0,1),(0,-1)]:
        ix=((V+[a,b,0]+(b*x[:,None])*[0,0,1])%5)@[25,5,1]
        M[np.arange(125),ix]-=1
    M/=8
    U=sum(np.exp((2j*np.pi*k)*(x[:,None]/25+(z[:,None]-z)/5)) for k in range(-2,3))/5
    U=U.real*((x[:,None]==x)&(y[:,None]==y))
    assert np.allclose(U.T@U,np.eye(125))
    rows=[]
    for A in [M,U@M@U.T]:
        eig,F=np.linalg.eigh(A)
        levels,idx=np.unique(eig.round(10),return_inverse=True)
        omega=np.sqrt([eig[idx==i].mean() for i in range(1,len(levels))])
        t=2*np.arange(81)[:,None]
        design=np.c_[np.ones(len(t)),t,np.sin(t*omega)/omega]
        impulse=t/125+np.sin(t*np.sqrt(eig[1:]))/np.sqrt(eig[1:])@(F[:,1:]*F[0,1:]).T
        weights=np.linalg.lstsq(design,impulse,rcond=None)[0]
        B=weights[2]/weights[1]/10
        assert np.max(abs(B-12.5*(F[:,1:11]@F[0,1:11])))<1e-10
        rows.append(B)
    rows=np.array(rows)
    assert np.max(abs(rows-np.load(here/'../../../round1083/robust/bank125.npy')[[0,2],0]))<1e-10
    return rows
if __name__=='__main__':
    rows=responses()
    np.savetxt(here/'detectors.csv',rows.T,fmt='%.12f',delimiter=',',header='heisenberg,carry',comments='')
    print([np.unique(b.round(9)).size for b in rows])
