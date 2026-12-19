import sys
sys.path.insert(0,'../../round934/front')
from common import *
from scipy.linalg import eigh
def calc(b,theta,eig=False):
    # real bond list, cell phase
    n=len(b)
    u=np.diag(b+np.roll(b,1)).astype(complex)
    u-=np.diag(b[:-1],-1)+np.diag(b[:-1],1)
    u[0,-1]=-np.exp(-1j*theta)*b[-1]
    u[-1,0]=np.conj(u[0,-1])
    l,v=eigh(u,driver='evd')
    speed=n*b[-1]*np.imag(v[0]*np.conj(v[-1])*np.exp(1j*theta))/np.sqrt(l)
    if eig:return l,v,speed
    return np.abs(speed)
if __name__=='__main__':
 for tab in [tour,pal()]:
    for theta in [np.pi/2,.3,2.8]:
        m=np.array([calc(r,theta)for r in tab.T[:10]])
        print(len(tab),theta,m[:,:5].max(0),m[:,5:].max(),flush=True)
