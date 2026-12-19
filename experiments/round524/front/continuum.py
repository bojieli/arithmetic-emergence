from summary import *
from scipy.special import j0
from scipy.optimize import brentq
def arrivals(r,dx=.001,n=100,dist=(40.,80.,120.)):
    m=band(np.array([0.]),.5,r,'y')[0][0,0]
    node,weight=np.polynomial.legendre.leggauss(n)
    def fun(t,x):
        t=np.atleast_1d(t)[:,None]
        lo=np.maximum(x-t,-5)
        u=lo+(5-lo)/2*(1+node)
        s=np.maximum(0,(t+u-x)*(t-u+x))
        return ((5-lo)/4*np.cos(np.pi*u/10)**4/3.75*j0(m*np.sqrt(s))@weight)
    a=np.full((4,3),np.nan)
    for col,x in enumerate(dist):
        t=np.arange(x-5,x+35,dx)
        signal=np.concatenate([fun(u,x) for u in np.array_split(t,50)])
        for k,f in enumerate(eps):
            ids=np.flatnonzero(abs(signal)>=f)
            if len(ids):
                i=ids[0]
                a[k,col]=brentq(lambda u:abs(fun([u],x)[0])-f,t[i-1],t[i])
    return a
if __name__=='__main__':
    for r in range(3):
        a=arrivals(r)
        b=arrivals(r,.0005,160)
        v=80/(a[:,2]-a[:,0])
        print('continuum',r,'max calibration delta',np.nanmax(abs(a-b)),flush=True)
        for th,t,u in zip(eps,a,v):print(th,'times',t,'speed',u)
        run(.03125,r,'y')
        x,d=times(.03125,r,'y')
        print('y h=1/32 compact',80/(d[1,:,2]-d[1,:,0]),'point',80/(d[0,:,2]-d[0,:,0]))
