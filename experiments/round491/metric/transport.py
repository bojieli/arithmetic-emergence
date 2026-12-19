import numpy as np
for p in [0,1,2,3]:
    q=1.5*p-1
    r=.91
    print('p',p,'q',q,'residual per gradient squared',p*(1-q/2)*r**(2*p-2))
    # measured gradient correction via 1D metric KG action discretized on constant chi
    for h in [.1,.05,.025,.0125]:
        x=np.array([-h,0,h])
        rho=(r**(p+1)+.3*(p+1)*x)**(1/(p+1))
        w=rho**q
        d=rho**(2-p)
        W=-w[1]*np.diff(.5*(d[:-1]+d[1:])*np.diff(w))[0]/h**2
        print(' h',h,'actual minus metric',p*r**(2*p-2)-W/(.3/r**p)**2)
# homogeneous rolling, constant massless perturbation on a time-affine vacuum
for h in [.1,.05,.025,.0125]:
    t=np.array([-h,0,h])
    rho=1+.2*t
    y=rho**2
    a=rho**-4
    remainder=np.diff(.5*(a[:-1]+a[1:])*np.diff(y))[0]/h**2
    print('rolling h',h,'KG residual',remainder)
