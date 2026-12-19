from step import *
def predict(q,w,zero=False,dt=.0625,cut=49):
    t,b=pulse(w)
    if zero:
        b1=pulse(w//2)[1][:380+w//2]
        b=np.r_[b1,b1[380:],np.zeros(340)]
        b[380+w//2:]*=-1
    n=12800 if w<=2880 else 25600
    z=np.load(f'norm_{q}_{n}.npz')
    h=np.exp(-float(z['eta'])*t)
    fr=z['fr'][:cut,:2]
    x=np.fft.irfft(fr.conj().T*np.fft.rfft(h*b,n)[:len(fr)],n)[:,:len(t)]/h
    H,E=integ(x,initial=0,axis=1)*1e6
    B=integ(b,initial=0)*1e6
    return np.stack([E,E+.046*H],axis=1),B[:,None]*g(q,dt)
if __name__=='__main__':
    for q in ['W','M','P','414']:
        for zero in (False,True):
            for w in ([720,1440,2880,5760,11520] if zero else [1440,2880,5760,11520]):
                v,s=predict(q,w,zero)
                v0,_=predict(q,w,zero,cut=37)
                print(q,zero,w,'continuum',summary(w,v)[:4].round(3),'dt',summary(w,v+s)[:4].round(3),'cut rms',summary(w,v-v0)[:2].round(3))
