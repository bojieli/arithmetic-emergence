from compare import *
from scipy.special import roots_legendre
# Lower witness uses a straight axial segment. The geometric-mean upper bracket
# is exact for the exponential envelope. Compare both costs with quadrature.
def solve(w,x,m):
    t=w.times
    U,V=w.W(t,x)
    upper=np.sqrt(np.diff(U)*np.diff(V))
    z,k=roots_legendre(m)
    s=.5*(z[:,None]+1)
    v=np.diff(x)
    y=x[:-1]+s*v
    r=t[:-1]+s
    b=.5*w.e*(w.F(r-y)-w.F(r+y))
    lower=.5*(k@(1+b))*np.sqrt(1-v*v)
    gap=1e6*(upper-lower)
    assert gap.min()>-2.e-6
    return gap
if __name__=='__main__':
    for label,w,x,u in cases():
        a=solve(w,x,16);b=solve(w,x,32)
        print(label,'gap μtime max,cum,second,quadrature bound',np.round([a.max(),a.sum(),a[450:].sum(),sum(abs(a-b))],8))
