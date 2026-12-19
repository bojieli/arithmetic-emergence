import sys
sys.path.insert(0,'../../round558/projection')
from dual import *
import json
def samples():
    for n in [554,558]:
        folder=Path(f'../../round{n}/compact')
        f=np.load(folder/'blind.npz');z=json.load(open(folder/'sealed.json'))
        if n==554:L=R=complex(z['real'],z['imag'])
        else:L,R=[complex(*z[k]) for k in ('left','right')]
        yield f['s'],f['d'] if n==558 else np.zeros_like(f['s']),L,R
if __name__=='__main__':
    c=Dual(empirical)
    for z in [c.template,dipole(empirical)[0],c.z]:
        x=np.fft.fft(np.hanning(681)[:,None,None]*z,axis=0)
        freq=2*np.pi*np.fft.fftfreq(681)
        for i in range(5):
            w=np.mean(abs(np.fft.fft(x,axis=-1)[:,:,i]/(5*340))**2,axis=-1)
            print(i,freq[np.argmax(w)],w.max()**.5)
