import numpy as np
from scipy.linalg import solve_banded
from screen import m,mu
def solve(R,h,b):
    x=np.arange(1,round(R/h))*h
    u=x*np.exp(-.5*(x/b)**2)
    norm=lambda z:z/np.sqrt(h*np.sum(z*z))
    u=norm(u)
    L=np.ones((3,len(x)))*(-1/h**2)
    def inv(z,shift):
        L[1]=shift+2/h**2
        return solve_banded((1,1),L,z)
    for k in range(2000):
        U=inv(u*u/x,1)/x
        T=np.sum(np.diff(np.r_[0,u,0])**2)/h
        I=h*np.sum(u*u*U)
        v=norm(inv(2*T/I*U*u,T))
        if np.max(abs(v-u))<1e-10:break
        u=v
    assert k<1999
    return 4*np.pi*mu*T/(m**3*I),np.sqrt(h*np.sum((x*u)**2))/mu,k
print('d3 NR lower bound',8*np.pi*mu/(m**3*np.sqrt(2*np.log(2)-1)))
print('R h initial, threshold trial J, rms, iterations')
for R,h in [(20,.05),(40,.05),(40,.025),(40,.0125),(40,.00625)]:
    for b in [.5,1.,4.]:
        print(R,h,b,*solve(R,h,b))
