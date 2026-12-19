from phase import *
def test(n,q):
    X,d=records(n,q)
    Z=X[:,:,1];L=Z.shape[1]
    r=n in long
    t=np.arange(L)
    if r:w=(t>=880)/81
    else:w=((t>=480)&(t<=680))*(t-580)/sum(np.arange(-100,101)**2)
    W=np.maximum(0,np.r_[w[::-1].cumsum()[::-1][1:],0])
    omega=np.mean(np.diff(components(Z[0])[0][:,0]))
    freq=2*np.pi*np.fft.fftfreq(8192)
    def power(z):
        u=unit(z);v=u/(u@u[0].conj())[:,None]-u[0]
        f=np.fft.fft(v*np.sqrt(W[:,None]),n=8192,axis=0)
        return (abs(f)**2).sum(1)/8192
    P=np.array([power(z) for z in Z])
    odd=(P[1]-P[2])*5e5/omega
    print('case',n,q,'carrier',omega)
    for lo,hi in [(-.89,-.69),(.69,.89),(-1.35,-.89),(.89,1.35)]:
        i=(freq>=lo)&(freq<hi)
        s=(np.sin(freq[i])*odd[i])
        print(lo,hi,'peak frequency %.5f; contribution %.6f; band rms on 0,+,−'%(freq[i][abs(s).argmax()],s.sum()),(P[:,i].sum(1)/sum(W))**.5)
if __name__=='__main__':
    for n,q in [(998,'m'),(985,'m'),(969,'m'),(998,'p'),(990,'p'),(1021,'p'),(998,'l')]:test(n,q)
