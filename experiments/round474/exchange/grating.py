from pathlib import Path
exec(Path('exchange.py').read_text().split('x=vel(80)')[0])
def sample(v,q,d=0,N=64):
    P=np.array(v)/np.sqrt(1-np.dot(v,v))
    z=np.arange(N)*4*np.pi/(q*N)
    f=np.sqrt(2)*np.cos(q*z/2+d/2)
    df=np.fft.ifft(np.fft.fft(f)*1j*np.fft.fftfreq(N,1/N)*q/2).real
    E=np.sqrt(1+P@P+q*q/4)
    phase=np.r_[E,P,0]
    # Re cos θ, Im sin θ, at θ=0. Contravariant derivative four-vectors.
    a=f[:,None]*phase
    b=np.outer(df,[0,0,0,1])
    W=a[:,:,None]*a[:,None,:]+b[:,:,None]*b[:,None,:]
    T=W-.5*(np.einsum('ij,kij->k',eta,W)+f*f)[:,None,None]*eta
    J=f*f+2*np.trace(W[:,1:,1:],axis1=1,axis2=2)
    fft=lambda arr:np.fft.rfft(arr,axis=0)[2]*2/N
    return fft(T),fft(J)
def curvature(v,w,q,N):
    a,j=sample(v,q,N=N)
    assert np.max(abs(a[3,:]))<1e-10
    def read(d):
        b,r=sample(w,q,d,N)
        assert np.max(abs(b[3,:]))<1e-10
        # normalize by both T00 amplitudes as well as propagator and unit-cell average cos².
        x=np.real(j.conj()*r)
        y=np.real(-4*a[0,1:3].conj()@b[0,1:3])
        z=np.real(direct(0,a.conj(),b))
        return np.array([x,x+y,z])/abs(a[0,0]*b[0,0])
    assert max(abs(read(np.pi/2)))<1e-10
    return (read(0)-read(np.pi))/2
print('N q, perpendicular amplitudes [R465,current,tensor], quadrupole contrast, mean residual at v=.5')
for N in [32,128]:
    for q in [.2,.1,.05,.025,.0125,.00625]:
        data=np.array([curvature([.5,0],p,q,N) for p in [[.5,0],[0,.5],[-.5,0],[0,-.5]]])
        print(N,q,data[1],(data[0]+data[2]-data[1]-data[3])/4,(data[:,2]-data[:,1]).mean())
print('one stationary probe at q=.00625',curvature([.5,0],[0,0],.00625,64))
