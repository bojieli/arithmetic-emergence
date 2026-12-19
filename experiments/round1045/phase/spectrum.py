from phase import *
def spectral(n,q):
    x,d=records(n,q);Z=x[:,:,1]
    t=np.arange(Z.shape[1])
    ret=n in long
    def weights(j):
        if ret:return ((t[j:]>=880)/81).astype(float)
        u=t[j:]
        return ((u>=480)&(u<=680))*(u-580)/sum(np.arange(-100,101)**2)
    w=weights(0)
    # weight on edge i→i+1 is sum of scores on all later samples
    W=np.maximum(0,w[::-1].cumsum()[::-1][1:])
    nfft=8192;freq=2*np.pi*np.fft.fftfreq(nfft)
    omega=np.mean(np.diff(components(Z[0])[0][:,0]))
    def series(z):
        u=unit(z)
        v=u/(u@u[0].conj())[:,None]-u[0]
        assert np.max(abs(v@u[0].conj()))<1e-12
        r=ray(z)[0]
        y=(v[:-1].conj()*v[1:]).sum(1)
        assert abs(np.angle(1+y)-r).max()<1e-12
        f=np.fft.fft(v,n=nfft,axis=0)
        g=np.fft.fft(v[:-1]*W[:,None],n=nfft,axis=0)
        cross=np.sum(g.conj()*f,axis=1)/nfft
        assert abs((np.exp(1j*freq)@cross).imag-W@y.imag)<1e-13
        return np.r_[W@r,W@y.imag],cross
    (a,p),(b,m)=[series(z) for z in Z[1:]]
    K=5e5/omega
    delta=(p-m)*K
    bins=[(0,.4),(.4,.69),(.69,.89),(.89,1.35),(1.35,1.8),(1.8,np.pi+.01)]
    contrib=lambda h:np.imag(np.exp(1j*h*freq)*delta)/h
    print(n,q,'omega',omega,'exact geometric and leading area converted constant rate',(a-b)*K)
    print('bands',np.round([np.sum(contrib(1)[(abs(freq)>=lo)&(abs(freq)<hi)]) for lo,hi in bins],5))
    print('pred cadence weighted all origins',np.round([contrib(h).sum()for h in [1,2,3,4,5,6]],4))
    print('single-tone prediction',np.round([np.sin(2*omega*h)/(h*np.sin(2*omega))*contrib(1).sum()for h in [1,2,3,4,5,6]],4))
    # Square-root score weighting yields a stable real spectral estimate
    def power(z):
        u=unit(z);v=u/(u@u[0].conj())[:,None]-u[0]
        window=np.sqrt(np.r_[W,0])
        return (abs(np.fft.fft(v*window[:,None],n=nfft,axis=0))**2).sum(1)/nfft
    P=K*(power(Z[1])-power(Z[2]))
    print('tapered bands',np.round([np.sum((np.sin(freq)*P)[(abs(freq)>=lo)&(abs(freq)<hi)]) for lo,hi in bins],5))
    print('tapered total',np.round(np.sin(freq)@P,5))
    print('tapered continuum interpolation',np.round(freq@P,5))
if __name__=='__main__':
    for n in [998,985,969,990,1021]:
        for q in ('lmp' if n in [998,985,969] else 'p'):spectral(n,q)
