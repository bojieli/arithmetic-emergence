import numpy as np, glob
for f in sorted(glob.glob('q*.txt')+glob.glob('v*.txt')):
    w=float(f[1:].split('_')[0])
    a=np.loadtxt(f,skiprows=1)
    q=a[:,-6]>=4000
    W=np.hanning(q.sum()); W/=W.sum()
    Z=a[q,:100].reshape(len(W),2,5,5,2)[:,1]
    Z=np.fft.fft(Z,axis=2)/5
    Z=np.fft.fft(Z*np.sqrt(W)[:,None,None,None],axis=0)/np.sqrt(len(W))
    P=-4*np.pi/5*np.real((Z[...,0]*Z[...,1].conj()).sum(1))
    assert abs(P.sum()-(a[q,-4]@W))<1e-15
    d=np.fft.fftfreq(len(W),.4)*2*np.pi
    def stats(k):
        y=P[:,k]*(1 if k==0 else 2)
        i=abs(y).argmax()
        return [y.sum(),d[i],y[i]]
    print(f,'%.6g'%P.sum(),*['%.6g'%v for k in range(3) for v in stats(k)])
