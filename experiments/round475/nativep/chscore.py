import glob,numpy as np
for f in sorted(glob.glob('*.chan')):
    y=np.loadtxt(f,skiprows=1)
    if y.ndim<2 or y[-1,0]<1599.9: continue
    assert np.max(abs(y[:,1]-y[:,2:-1].sum(axis=1)))<1e-12
    print(f,'Ftot F0 F1 ... FQ')
    for a,b in [(400,1600),(600,1200),(1000,1600)]:
        z=y[(y[:,0]>=a)&(y[:,0]<b)]
        print(a,b,' '.join('%.6g'%v for v in np.average(z[:,1:],axis=0,weights=np.hanning(len(z)))))
