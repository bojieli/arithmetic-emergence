from extend import *
def contour(q,w):
    if w==2880:return predict(q,w,True)
    d=np.load(f'../../round1039/adiabatic/freq_{q}_6400_0.0013.npz')
    t,b=pulse(w)
    b1=pulse(w//2)[1][:380+w//2]
    b=np.r_[b1,-b1[380:],np.zeros(340)]
    n=6400
    h=np.exp(-.0013*t)
    f=d['fr'][:,:2]
    x=np.fft.irfft(f.conj().T*np.fft.rfft(h*b,n)[:len(f)],n)[:,:len(t)]/h
    H,E=integ(x,initial=0,axis=1)*1e6
    B=integ(b,initial=0)*1e6
    return np.stack([E,E+.046*H],axis=1),B[:,None]*g(q,.0625)
def val(q,w):
    v,s=contour(q,w);p=v+s
    print(q,w,'pred',summary(w,p)[:4].round(2))
    k={'W':'l','M':'m','P':'p'}.get(q,q)
    path=Path('../../round1053/balanced/')
    if not (path/f'{k}_{w}_-1.npz').exists():return
    a,b=[np.load(path/f'{k}_{w}_{j}.npz')['e'] for j in [1,-1]]
    start=1820-w//2-380
    odd=(a-b)[start:start+len(p)]*5e5
    even=(a+b)[start:start+len(p)]*5e5
    print('odd',summary(w,odd)[:4].round(2),'even',summary(w,even)[:4].round(2),'rms mismatch',summary(w,odd-p[:len(odd)])[:2].round(2))
if __name__=='__main__':
    for w in [720,1440,2880]:
        for q in ['W','M','P','414']:val(q,w)
