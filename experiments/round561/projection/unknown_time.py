from unknown_j import *
def filt(x,lo,hi):
    n=len(x)
    w=np.hanning(n)[:,None]
    f=np.fft.fftfreq(n)*2*np.pi
    return np.fft.fft(x*w,axis=0)[(f>lo)&(f<hi)]
def offsets(x,n):
    return np.moveaxis(np.lib.stride_tricks.sliding_window_view(x,n,axis=0),-1,1)
rng=np.random.default_rng(561)
if __name__=='__main__':
    c=Unknown()
    for n in [64,128,240,400]:
        zz=offsets(c.z,n)
        freq=np.fft.fftfreq(n)*2*np.pi
        score=np.fft.fft(zz*np.hanning(n)[None,:,None,None],axis=1)[:,(freq>-.9)&(freq<-.7)]
        results=[]
        for k,(_,_,L,R) in zip([554,558],samples()):
            w=fields(k,'blind')
            for j in range(5):
                for t in rng.integers(681-n+1,size=8):
                    s,d=w[:,t:t+n,:,j]
                    a=filt(s,-.9,-.7)
                    dist=np.sum(abs(score-a[None,:,:,None])**2,axis=(1,2))
                    t0,i=np.unravel_index(np.argmin(dist),dist.shape)
                    def fit(x,y):
                        u,v=filt(x,-.5,-.25),filt(y,-.5,-.25)
                        return np.conj(np.vdot(v,u)/np.vdot(v,v))
                    sl=slice(t0,t0+n)
                    u=fit(s-c.z[sl,:,i],c.template[sl,:,i])
                    v=fit(d,c.d[sl,:,i])
                    results.append([float(t0==t),float(i==j),abs(t0-t),max(abs(u-v-L),abs(u+v-R))])
        print(n,'fraction time,j correct and mean errors',np.mean(results,axis=0),'median/max amp error',np.quantile(np.array(results)[:,-1],[.5,1]))
