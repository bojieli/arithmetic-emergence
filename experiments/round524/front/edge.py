from summary import *
from scipy.integrate import quad
from scipy.optimize import brentq
def edge(z):
    theta=np.pi/10
    def f(u):
        return np.exp(-u*z*np.sin(theta)-u**5)*np.sin(u*z*np.cos(theta))/u
    return .25-(theta+quad(f,0,2,epsabs=1e-14,epsrel=1e-13)[0])/(2*np.pi)
def first(threshold):
    # Largest positive scaled distance at which |G| exceeds threshold
    last=0.
    for z in np.arange(35,0,-.025):
        if abs(edge(z))>=threshold:return brentq(lambda v:abs(edge(v))-threshold,z,z+.025)
def scaled(h,d,thresholds):
    ds=h/np.hypot(*directions[d])
    N=10*int(np.ceil(480/ds/10))
    q=2*np.pi*np.arange(1+N//2)/N
    a,bdir=directions[d]
    om=np.sqrt(grad(a*q,h)+grad(bdir*q,h)+sym(a*q)+sym(bdir*q))
    scale=np.full_like(q,2/(N*ds));scale[[0,-1]]*=.5
    power=(np.sinc(2.5*q/np.pi)/np.sinc(.5*q/np.pi))**2
    eta=(a**6+bdir**6)/(a*a+bdir*bdir)**3
    for target in [40,80,120]:
        J=int(round(target/ds/5))*5
        x=J*ds
        width=(x*(5*h)**4*eta/180)**.2
        amp=scale*power*np.cos(q*J)
        # sample z by a 2-term recurrence near the front, then interpolate.
        Z=np.linspace(26,0,1301)
        t=x-width*Z;dt=t[1]-t[0]
        c=2*np.cos(dt*om)
        y=np.empty(len(t))
        for start in range(0,len(t),100):
            s=t[start]
            prev=(s-dt)*np.sinc(om*(s-dt)/np.pi)
            cur=s*np.sinc(om*s/np.pi)
            for k in range(start,min(len(t),start+100)):
                y[k]=cur@amp
                prev,cur=cur,c*cur-prev
        y=abs(y)
        result=[]
        for e in thresholds:
            i=np.flatnonzero(y>=e)[0]
            assert i>0
            result.append(Z[i-1]-.02*(e-y[i-1])/(y[i]-y[i-1]))
        print(d,h,x,width,' '.join('%.5f'%z for z in result),'outer',y[(Z>=18.1)&(Z<=19.5)].max(),flush=True)
if __name__=='__main__':
    print('pred',*[first(e) for e in eps],flush=True)
    for d in ['y','diag']:
        for h in [.125,.0625,.03125,.015625,.0078125]:scaled(h,d,eps)

if __name__=="__main__":
    for h in [1/256,1/512]:scaled(h,"y",eps)
