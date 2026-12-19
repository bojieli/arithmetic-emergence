from weak import *
from scipy.optimize import root as roots

def unit(v):
    z=np.array([v[0]+1j*v[1],v[2]+1j*v[3]])
    b=np.array([1,*z,*z[::-1]])
    return b/np.linalg.norm(b)
def grad(c):
    a=U@c
    return U.conj().T@(2*(K@abs(a)**2)*a+2*a.conj()*(L@(a*a)))/25
def resid(v):
    c=unit(v)
    g=grad(c)-2*E(c)*c
    return g[1:3].copy().view(float)
z=roots(resid,[.04,-.68,.27,-.09],tol=1e-13)
c=unit(z.x)
if __name__=='__main__':
    print(z.x,c,E(c),grad(c)-2*E(c)*c)
    a=(U@c).reshape(5,5)
    g=a[-y,x]*np.exp(-2j*np.pi*2*x*y/5)
    print('R',np.vdot(a,g)/np.vdot(a,a))
    print('conj',np.vdot(a,a[:,(-np.arange(5))%5].conj())/np.vdot(a,a))
    print(np.round(a,5))
    Y=(U.conj().T@(U.reshape(5,5,5)[-y,x]*np.exp(-2j*np.pi*2*x*y/5)[:,:,None]).reshape(25,5))/12.5
    print(Y)
