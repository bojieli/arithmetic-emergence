import numpy as np,glob
for f in sorted(glob.glob('coh0*.npz')):
    w=float(f[3:-4])
    d=np.load(f);t=d['t']
    pred=next(list(map(float,l.split()[2:])) for l in open('dipfine.log') if l.startswith('dipfine '+str(w)+' '))
    print('ω',w,'prediction',pred[:3])
    for first,last in [(1000,6000),(500,4500),(2000,6000)]:
        q=(t>=first)&(t<=last)
        window=np.hanning(sum(q))
        A=np.einsum('n,nxi->xi',np.exp(2j*w*t[q])*window/window.sum(),d['sig'][q])
        p=-8*np.pi/5*(A[:,0]*A[:,1].conj()).real
        print(first,last,p.sum(),p[0],p[2])
