"""Independent positive frequency witness check with finer spectral/radial grid."""
from trial import *
from numpy.polynomial.chebyshev import chebval
def test(m,coeff):
 k,a=roots_legendre(96);q=chebval(k,coeff)*(1+k)/10000;k=(1+k)*.1;a*=.1
 x,h=roots_legendre(56);x=(x+1)*R/2;h*=R/2
 y=np.sqrt(2/np.pi)*np.outer(x*np.sqrt(h),k*a*q)
 V=y*spherical_jn(0,np.outer(x,k))
 G=-c*k*y*spherical_jn(1,np.outer(x,k))
 w=np.hypot(m,c*k)
 M=np.vstack([w*V,m*V,G])/w/np.sqrt(2)
 t=np.linspace(-128,128,2049)
 ret=np.sum(abs(M@np.exp(-1j*np.outer(w,t)))**2,axis=0)/np.sum(a*q*q)
 print(m,t[np.argmin(ret)],ret.min(),ret[0],ret[len(t)//2],ret.max())
 assert ret.min()>.532
test(m1,[-21626,28535,7817,-10724,-5534,2743,1843])
test(mc,[-21372,27205,7463,-12539,-5573,4206,2309])
