from kernel import *
def analyze(q,k):
    # Uniform sample kernel including trapezoidal primitive. Unit response cancels in all zero-area signals.
    idx=(k.t>=155)&(k.t<1811);n=idx.sum();t=k.t[idx];dt=1/16
    delta=k.r[:,idx]/dt-1.
    coeffs=np.fft.rfft(delta,axis=1)/n
    freq=np.fft.rfftfreq(n,dt)
    for j,c in enumerate(coeffs):
        order=np.argsort(abs(c[1:]))[::-1]+1
        print(q,j,'DC',round(c[0].real,6),'dominant non-DC harmonics periods / abs Fourier amplitude')
        print(np.c_[1/freq[order[:6]],2*abs(c[order[:6]])].round(6))
        for s in (1,2,3):
            X=parts(t,s)[:,0].sum(0)
            v=np.fft.rfft(X)
            term=2*np.real(c*v.conj())*dt*1e6*E;term[[0,-1]]*=.5
            print('s',s,'exact, first 1/2/4/8/16/32/64, absolute sum, >.05',np.round([k.split(s).sum(0)[j],*[term[1:i+1].sum()for i in [1,2,4,8,16,32,64]],abs(term).sum(),abs(term[freq>.05]).sum()],3))
            print('strongest signed bands',[(i,round(float(term[i]),2))for i in map(int,np.argsort(abs(term))[::-1][:5])])
if __name__=='__main__':
    for q in 'lmp':analyze(q,Kernel(q))
