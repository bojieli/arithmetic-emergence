from batch import *
import csv
def spectrum(y):
    n=y.shape[1];nu=np.pi*np.arange(2*n+1)/(2*n)
    f=np.fft.fft(y*np.hanning(n)[None,:,None,None,None],axis=1,n=4*n)
    p=(abs(f)**2).mean(axis=3)
    p=p[:,:2*n+1]+p[:,(-np.arange(2*n+1))%(4*n)]
    p[:,[0,-1]]*=.5
    return nu,p
def fit(p,nu,h,dt):
    # shape (batch,omega,species,modes)
    i=p.argmax(1).clip(1,len(nu)-2)
    prev,now,nex=[np.log(np.take_along_axis(p,(i+j)[:,None],axis=1)[:,0]+1e-30)for j in (-1,0,1)]
    peak=nu[1]*(i+.5*(prev-nex)/np.minimum(-1e-12,prev+nex-2*now))
    x=2*np.pi*np.arange(1,9)/256
    k=4*np.sin(h*x/2)**2*(1+np.sin(h*x/2)**2/3)/h**2
    omega=(2*np.sin(peak*dt/2)/dt)**2
    q=k-k.mean()
    return np.sqrt(np.maximum((omega*q).sum(2)/np.dot(q,q),0)),peak
def score(f,writer):
    with np.load(f)as a:
        y,h,dt,stats=[a[k] for k in ('y','h','dt','stats')]
    nu,p=spectrum(y);mean=p.mean(0)
    c,peak=fit(mean[None],nu,h,dt)
    core=((abs(nu[:,None,None]-peak[0])<.02)*mean).sum(0)/mean.sum(0)
    low=mean[nu<.1]
    lowpeak=nu[low.argmax(0)]
    share=((abs(nu[nu<.1,None,None]-lowpeak)<.01)*low).sum(0)/low.sum(0)
    l=(low.sum(0)/mean.sum(0)).mean(1)
    ca=[]
    for a in np.split(y,2,axis=1):
        w,b=spectrum(a)
        ca.append(fit(b.mean(0,keepdims=True),w,h,dt)[0][0])
    halves=abs(ca[1]-ca[0])
    qualified=core.min()>=.5 and np.all(c>0) and halves.max()<.03
    rng=np.random.default_rng(531)
    weights=rng.multinomial(len(y),np.ones(len(y))/len(y),size=128)
    gaps=[]
    for u in np.split(weights,16):
        a=fit((u@p.reshape(len(y),-1)).reshape((-1,)+p.shape[1:]),nu,h,dt)[0]
        gaps.extend(a[:,1]-a[:,0])
    ci=np.quantile(gaps,[.025,.975])
    print(f.stem,'c',*c[0].round(5),'gap',*ci.round(4),'split',halves.max().round(4),'core',core.min().round(3),'ok',qualified,'LF',l.round(4),'LF floor',share.min(1).round(2),flush=True)
    writer.writerow([f.stem,*c[0],*ci,*halves,core.min(),qualified,*l,*share.min(1),*peak.ravel(),*lowpeak.ravel()])
if __name__=='__main__':
    with open('interpolated.csv','w') as o:
        writer=csv.writer(o)
        writer.writerow('file c1 c2 gap025 gap975 split1 split2 core qualified low1 low2 coherence1 coherence2'.split()+[f'{k}{r}_{i}'for k in ['om','lowomega']for r in [1,2]for i in range(1,9)])
        for f in sorted(Path('traces').glob('*.npz')):score(f,writer)
