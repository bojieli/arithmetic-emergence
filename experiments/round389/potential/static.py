import numpy as np
from scipy.linalg import solve_banded
from scipy.special import erf
def solve(A,s,p,c,h,L):
 r=np.arange(h,L+h,h)
 f=A*r*np.exp(-.5*(r/s)**2)/(2*np.pi*s**2)**1.5
 u=A*erf(r/(s*2**.5))/(4*np.pi)
 # Cell centered outer face at L+h/2. Zero derivative of r times the potential.
 B=np.full((3,len(u)),-1/h**2)
 for it in range(60):
    d=c*(u/r)**(p-2)
    B[1]=2/h**2+(p-1)*d
    B[1,-1]-=1/h**2
    rhs=f+(p-2)*u*d
    v=solve_banded((1,1),B,rhs)
    err=abs(u-v).max()
    u=v
    if err<1e-10:break
 assert err<1e-10 and u.min()>0
 j=int(160/h)-1
 grad=(u[j-1]/r[j-1]-u[j+1]/r[j+1])/(2*h)
 flux=(f-u*d)*r
 assert abs(flux[:j+1].sum()*h-160**2*grad)<.001*A
 return grad*4*np.pi*160**2/A
for p in [4,6]:
 for c in [0,.1,1,10]:
    for A in [1,20]:
     for s in [8,16]:
        a,b,d=[solve(A,s,p,c,h,L) for h,L in [(.5,2048),(.25,2048),(.25,4096)]]
        print(p,c,A,s,d,abs(b-a),abs(d-b),flush=True)
        if not c:assert abs(d-1)<1e-5
