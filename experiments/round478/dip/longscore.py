import glob,numpy as np
for f in sorted(glob.glob('L*.npz')):
    y=np.load(f);a=y['a']; z=y['sig'];w=float(f[1:].split('_')[0])
    for lo in range(0,40000,5000):
        u=a[lo:lo+5000]
        win=np.hanning(len(u));win/=win.sum()
        Y=np.fft.fft(z[lo:lo+5000]*np.sqrt(win[:,None,None]),axis=0)/np.sqrt(len(u))
        k=2*np.pi*np.fft.fftfreq(len(u))
        p=-8*np.pi/5*(Y[...,0]*Y[...,1].conj()).real.sum(1)
        band=abs(k+2*w)<.003
        peak=k[np.argmax(p*(~band))]
        print(f,lo,*['%.6g'%v for v in [win@u[:,5],p.sum(),p[band].sum(),peak,u[:,1].mean(),np.ptp(u[:,-1]),u[-1,6]]])
