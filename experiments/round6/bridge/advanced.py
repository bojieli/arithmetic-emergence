"""Circular-polarization Rayleigh bound for the lightest nonneutral sector."""
from math import sin,pi,exp,sqrt
from cmath import exp as cexp
def upper(p):
    F=2*pi/p;d=2*sin(F/2);z=cexp(1j*F)
    g=[exp(-F*min(j,p-j)**2/2) for j in range(p)]
    y=[cexp(1j*F*j) for j in range(p)]
    h=[(1-z*y[j])*g[j]-1j*(g[(j+1)%p]-z*g[j]) for j in range(p)]
    div=[g[j-1]-g[j]-1j*(y[j].conjugate()-1)*g[j] for j in range(p)]
    kx=[h[(j+1)%p]-h[j]-(z-1)*g[j] for j in range(p)]
    ky=[(y[j]-1)*h[j]+1j*(z-1)*g[j] for j in range(p)]
    norm=lambda v:sum(abs(x)**2 for x in v)
    denom=2*norm(g)-(1+d)/d*norm(div)
    bound=sqrt((norm(kx)+norm(ky))/denom)/d
    assert 1<=bound<=1+5/p
    return dict(p=p,ratio_bound=bound)
