import numpy as np,glob
for f in sorted(glob.glob('q*.txt')+glob.glob('b*.txt')+glob.glob('v0.38798*.txt')):
    d=np.loadtxt(f,skiprows=1)
    if len(d)<30001: continue
    w=float(f[1:].split('_')[0])
    t=d[:,-6]; z=d[:,50:100].reshape(len(t),5,5,2)@np.eye(2)
    Z=np.fft.fft(z,axis=2)[:,:,1,:]/5
    q=t>=4000
    W=np.sqrt(np.hanning(sum(q)))
    F=np.fft.fft(Z[q]*W[:,None,None],axis=0)/np.sqrt((W@W)*len(W))
    p=-8*np.pi/5*np.real((F[...,0]*F[...,1].conj()).sum(axis=1))
    k=2*np.pi*np.fft.fftfreq(len(W),.4)
    band=abs(k-2*w)<.003
    k0=np.argmax(p*(~band))
    s=[]
    for a,b in [(1000,4000),(4000,8000),(8000,12000)]:
        A=np.hanning(sum((t>=a)&(t<b)))
        s.append(A@d[(t>=a)&(t<b),-4]/A.sum())
    print(f,*['%.5g'%v for v in [p.sum(),p[band].sum(),p[~band].sum(),k[k0],p[k0],*s]])
