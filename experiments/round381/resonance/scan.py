from bands import *
def strength(r,k,s=0,T=160):
    w,z,m,c=par(r,k,s)
    t=np.arange(T//2,T+1)[:,None]
    def sinc(f):return t*np.sinc(f*t/(2*np.pi))*np.exp(-.5j*f*t)
    a=np.exp(1j*z*t)*sinc(2*w+z)
    b=np.exp(-1j*z*t)*sinc(2*w-z)
    R=-(a-b)*c/(2j*z)
    V=-(a+b)*c/2
    return np.mean(abs(V)**2+abs(z*R)**2,axis=0)/(2*w*w)
if __name__=='__main__':
    from scipy.optimize import brentq
    for s in [0,-.1,-.3,.3]:
       def F(k):return strength(2,k,s).sum()/strength(1,k,s).sum()
       print(s, [(round(k,2),round(F(k),3)) for k in np.arange(0,1.301,.05)])
       print('roots',[(k,brentq(lambda p:F(p)-1,k,k+.01))for k in np.arange(0,1.3,.01) if (F(k)-1)*(F(k+.01)-1)<0])
    for r in [1,2]:
       print(r,strength(r,0))
