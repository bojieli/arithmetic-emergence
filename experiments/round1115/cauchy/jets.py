"""Leading local corrections in the rest Gaussian variables."""
exec(open('verify.py').read().split('def compare')[0])
def study(v):
    u,wr=roots_legendre(400)
    r=300*(1+u)
    u,wa=roots_legendre(160)
    R,U=np.meshgrid(r,u,indexing='ij')
    r=R.ravel();mu=U.ravel()
    w=(np.outer(wr,wa)*R**2).ravel()
    rho=r*np.sqrt(1-mu**2);z=r*mu*np.sqrt(1-v*v)
    gamma=1/np.sqrt(1-v*v)
    B=A*np.exp(-.5*r**2/W**2)
    Z=gamma*z;T=-v*Z
    exact=tilted(rho,z,v);base=rigid(rho,z,v)
    # scalar solution neglecting spatial gradients and evolution of incident amplitude
    S=-.5*m*m*B**2
    d0=S*T*T/2
    dt=S*T
    dz=-2*Z/W**2*d0
    p0=gamma*(dt-v*dz)
    # forced second harmonic
    m2=np.sqrt((1-np.cos(4*np.pi/5))/4)
    def drive(w,l):
        e=np.exp(-1j*w*T)
        f=e-np.cos(l*T)+1j*(w/l)*np.sin(l*T)
        df=-1j*w*e+l*np.sin(l*T)+1j*w*np.cos(l*T)
        return f/(l*l-w*w),df/(l*l-w*w)
    a,b=drive(2*m,m2)
    k2=-(.5*m2**2+m*m)*(B/2)**2
    d2=k2*a
    p2=gamma*(k2*b+2*v*Z/W**2*d2)
    # fundamental diffraction by resonance limit
    k1=B/2*(r*r/W**4-3/W**2)
    dk1=-Z/W**2*k1+B*Z/W**4
    a=1j/(2*m)*(T*np.exp(-1j*m*T)-np.sin(m*T)/m)
    b=1j/(2*m)*((1-1j*m*T)*np.exp(-1j*m*T)-np.cos(m*T))
    d1=k1*a
    p1=gamma*(k1*b-v*dk1*a)
    model=np.stack([np.array([d0,d1,d2]),np.array([p0,p1,p2])],axis=1).transpose(2,1,0)
    delta=np.fft.rfft(exact-base,axis=-1)/5
    def norm(y):return np.sqrt(np.sum(w[:,None,None]*abs(y)**2,axis=0))
    def total(y):return np.sqrt(np.sum(np.array([1,2,2])*norm(y)**2,axis=1))
    print(v,'fractional remaining by channel',norm(delta-model)/norm(delta))
    for tag,ys in [('scalar',model*[1,0,0]),('all',model)]:
        print(v,tag,'fractional remaining all fields',total(delta-ys)/total(delta))
for v in [.2,.3]:study(v)
