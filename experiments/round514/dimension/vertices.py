import numpy as np
rng=np.random.default_rng(514)
x,z=np.mgrid[0:5,0:5]
def energy(X,kind):
    avg=lambda a:a.mean(axis=(-1,-2))
    d=0
    for Y in [np.roll(X,-1,axis=-2),X[...,x,(x+z)%5]]:
        q=(X**2-Y**2)**2/64
        if kind=='cube':q=(X**3-Y**3)**2/144
        if kind=='edge':q=q*(X**2+Y**2)/2
        d=d+avg(q)
    return d*avg(X**2) if kind=='cell' else d
def linear(X):return (4*X-np.roll(X,-1,axis=-2)-np.roll(X,1,axis=-2)-X[...,x,(z+x)%5]-X[...,x,(z-x)%5])/8
A=rng.normal(size=(5,1))
B=rng.normal(size=(5,1))
p,q=np.mgrid[0:9,0:9]
for mode in ('orig','cell','edge','cube'):
    def term(a,b,i,j):
        U=A*np.exp(2j*np.pi*a*z/5)
        V=B*np.exp(2j*np.pi*b*z/5)
        f=1+U*np.exp(2j*np.pi*p/9)[...,None,None]+V*np.exp(2j*np.pi*q/9)[...,None,None]
        return np.fft.fft2(energy(f,mode))[i,j]/81
    tests=[term(1,-2,2,1),term(1,2,1,2),term(1,2,1,1)]
    u=rng.normal(size=(5,5))
    v=np.exp(2j*np.pi*np.arange(9)/9)
    e=energy(1+u*v[:,None,None],mode)
    err=abs(2*np.fft.fft(e)[2]/9-np.mean(u*linear(u)))
    print(mode,'Hessian ray error',err,'[1,1,-2] [1,2,2] [1,2] magnitudes',np.abs(tests))
    assert err<1e-12 and min(np.abs(tests[:2]))>1e-5 and abs(tests[2])<1e-12
