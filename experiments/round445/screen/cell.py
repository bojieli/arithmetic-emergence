# y-dependent (cell-transverse) linear stability of rotating lumps in d dimensions.
# 25-component block per radial node as in round406/lift/hess.py + eigen.py; radial operator from radial.Grid (l=0).
# usage: python3 transverse.py d R h J0 W0 w1,w2,...
import sys,os
os.environ.setdefault('OMP_NUM_THREADS','12')
from base import *
import scipy.linalg as la
I25=np.eye(25);xx,zz=np.indices((5,5)).reshape(2,-1)
U25=I25[5*((xx+1)%5)+zz];W25=I25[5*xx+(xx+zz)%5]
def lap(j):
    A=W25*np.exp(2j*np.pi*j/5);return (4*I25-U25-U25.T-A-A.conj().T)/8
L0=lap(0).real
dz=np.subtract.outer(np.arange(5),np.arange(5))
T25=np.kron(np.eye(5),np.eye(5)-.8*np.cos(2*np.pi*dz/5))
Q25=np.kron(np.eye(5),(np.cos(2*np.pi*dz/5)+4*np.cos(4*np.pi*dz/5))/10)
J25=np.kron(np.eye(5),(np.sin(2*np.pi*dz/5)+2*np.sin(4*np.pi*dz/5))/5)
assert np.allclose(J25@J25,-Q25)
def hessj(X,j,om):
    Mj=lap(j);Bm=X[:,:,None]*X[:,None,:]*Mj+.5*((X**2)@L0)[:,:,None]*I25
    return (Bm+T25@Bm@T25)*.5-om**2*Q25
