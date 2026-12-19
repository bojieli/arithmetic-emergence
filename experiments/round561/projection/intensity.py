from once import *
def angular(n,k,j=0):
    f=np.load(f'../../round{n}/compact/data/w_b_260_{j}_{k}_2_0.05_1100.npz')
    mode='fixed' if 'fixed_64_0' in f else 'lab'
    return np.stack([f[f'{mode}_64_{l}'][:,:2] for l in range(7)],axis=-1)
def scalar(w,lmax=6,mode='intensity'):
    X,W=np.polynomial.legendre.leggauss(12)
    V=np.polynomial.legendre.legvander(X,lmax)
    z=w[:,:,:lmax+1]@V.T
    if mode=='intensity':z=abs(z)**2
    elif mode=='raw':z=z.real
    o=z@(V[:,:3]*W[:,None]*np.arange(.5,3))
    if mode=='intensity':o=o/o[:,:,:1]
    return o[:,:,2],o[:,:,1]
class Intensity(Once):
    def __init__(self,lmax=6,mode='intensity'):
        super().__init__(empirical)
        def wave(n,k):return scalar(angular(n,k),lmax,mode)
        self.z[:,:,0]=wave(540,'cut')[0]
        self.template[:,:,0]=(wave(540,'mirror')[0]-wave(544,'minus')[0])/2
        self.d[:,:,0]=wave(547,'opp')[1]
if __name__=='__main__':
    from score import L,R,y
    for mode in ['intensity','raw']:
        for lmax in [2,6]:
            c=Intensity(lmax,mode)
            for band in ([(-.50,-.25)] if mode=='intensity' else [(-.1,.1),(-.1,-.001),(-.78,-.56)]):
                errs=[]
                for j in range(5):
                    s,d=scalar(angular(561,'blind',j),lmax,mode)
                    l,r,b,m=c.run(s,d,band=band)
                    errs.append([abs(l-L[j]),abs(r-R[j]),abs(m-y[j])])
                print(mode,lmax,band,np.max(errs,axis=0))
