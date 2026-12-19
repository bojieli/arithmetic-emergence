from run import *
def accel(x,h,c2):
    d=lambda t:np.roll(x,t,axis=1)
    lap=(-d(2)-d(-2)+16*(d(1)+d(-1))-30*x)/(12*h*h)
    b=x*x
    grad=x*(4*b-np.roll(b,1,2)-np.roll(b,-1,2)-b[:,:,z[:,None],(z[None,:]-z[:,None])%5]-b[:,:,z[:,None],(z[None,:]+z[:,None])%5])/16
    a=lap@c2-grad
    return a-a.mean(axis=(1,2,3),keepdims=True)
def test(v,n=128,dt=.1):
    p=prep(n,1,1e-3)
    inp=np.vstack((p,np.zeros_like(p),np.zeros_like(p))).tobytes()+B[:,0].copy().tobytes()
    s=subprocess.check_output(['./response',str(n),str(dt),*map(str,v),'400','warmonly'],input=inp)
    x,p=np.frombuffer(s,float).reshape(-1,2,n,5,5)[-1]
    h=256/n
    c2=W[0]+v[0]**2*W[1]+v[1]**2*W[2]
    base=x+dt*p+.5*dt**2*accel(x[None],h,c2)
    q=2*np.pi*np.array([1,6,10])/256
    k2=4*np.sin(q*h/2)**2*(1+np.sin(q*h/2)**2/3)/h**2
    theta=q[:,None]*(h*np.arange(n))
    wave=np.stack([np.cos(theta),np.sin(theta)],axis=1)
    def step(du):
        y1=base+dt*du
        return 2*y1-x+dt**2*accel(y1,h,c2)
    for j in range(2):
        phi=(wave[:,:,:,None,None]*B[j,0]).reshape(-1,n,5,5)
        for eps in (.02,.2):
            y=(step(eps*phi)-step(-eps*phi))/(2*eps)
            a=(2*dt-(y*phi).sum(axis=(1,2,3))*2/n)/dt**3
            a=a.reshape(3,2)
            derivative=np.diff(a,axis=0)/np.diff(k2)[:,None]
            print(n,v,j+1,eps,'true c²',v[j]**2,'cos-only',*derivative[:,0],'dual',*derivative.mean(1))
            assert np.max(abs(derivative.mean(1)-v[j]**2))<1e-7
for v in [(.8,1.2),(1.2,.8),(1.,1.)]:
    test(v)
    test(v,256,.05)
