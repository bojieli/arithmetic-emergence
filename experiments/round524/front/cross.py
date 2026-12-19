from edge import *
def direct(L,h,x):
    N=int(L/h)
    q=2*np.pi*np.arange(N//2+1)/N
    om=np.sqrt(grad(q,h)+(4*np.sin(q[:,None]*j/2)**2*b).sum(1))
    p=np.sinc(2.5*q/np.pi)**2/np.sinc(.5*q/np.pi)**2
    C=2*np.cos(q*round(x/h))*p/L
    C[[0,-1]]*=.5
    width=(x*(5*h)**4/180)**.2
    def response(z):
        s=x-z*width
        return C@(s*np.sinc(om*s/np.pi))
    z=np.linspace(18.1,19.5,29)
    y=abs(np.array([response(v)for v in z]))
    k=y.argmax()
    print(L,h,x,z[k],y[k],response(18.79474),flush=True)
for L in [480,960]:
    for x in [80,120]:direct(L,1/512,x)
