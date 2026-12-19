from phase import *
from scipy.signal import butter,sosfiltfilt
def filtered(X,lo,hi):
    out=[]
    for z in X:
        p=phase0=components(z)[0][:,1]
        u=unit(z)
        v=u/(u@u[0].conj())[:,None]-u[0]
        # Remove just the negative rotating part with lowpass after demodulation
        t=np.arange(len(z))
        e=np.exp(1j*(hi+lo)*t/2)[:,None]
        filt=butter(4,(hi-lo)/(2*np.pi),output='sos')
        delta=sosfiltfilt(filt,e*v,axis=0)/e
        # preserve the original axis and projected phase at the launch
        delta-=delta[0]
        correction=(v-delta+u[0])*np.exp(1j*p[:,None])
        Y=components(correction)[0]
        assert np.max(abs(Y[:,1]-p))<1.e-9
        out.append(Y)
    return out
def study(n,q):
    X,d=records(n,q)
    Z=X[:,:,1]
    t=np.arange(len(Z[0]))
    def gap(C):return pair(np.array([stat(age(z,C[0],t),t,n in long) for z in C[1:]]))[:,2]
    a=gap([components(z)[0] for z in Z])
    print(n,q,'original, remove −2Ω ±0.1, ±0.15, −3Ω ±0.23 ',a,*[gap(filtered(Z,lo,hi))for lo,hi in [(.69,.89),(.64,.94),(.97,1.43)]])
if __name__=='__main__':
    for n in [998,985,969,990,1021,1006,1018,1041,1014]:
        for q in ('lmp' if n in [998,985,969,1014] else 'lp' if n in [1006,1018] else 'p'):
            try:study(n,q)
            except FileNotFoundError:pass
