from batch import *
import csv
def fit(y,h,dt):
    n=y.shape[1];nu=np.pi*np.arange(2*n+1)/(2*n)
    # complex Fourier coordinates. Sum opposite frequencies and both quadratures.
    f=np.fft.fft(y*np.hanning(n)[None,:,None,None,None],axis=1,n=4*n)
    p=(abs(f)**2).mean(axis=(0,3))
    p=p[:2*n+1]+p[(-np.arange(2*n+1))%(4*n)]
    p[[0,-1]]*=.5
    peak=nu[p.argmax(0)]
    core=((abs(nu[:,None,None]-peak)<.02)*p).sum(0)/p.sum(0)
    low=p[nu<.1].sum(0)/p.sum(0)
    x=2*np.pi*np.arange(1,9)/256
    k=4*np.sin(h*x/2)**2*(1+np.sin(h*x/2)**2/3)/h**2
    omega=(2*np.sin(peak*dt/2)/dt)**2
    slope,intercept=np.polyfit(k,omega.T,1)
    return np.sqrt(np.maximum(slope,0)),core.min(1),low.mean(1),peak,intercept
def score(f,writer):
    with np.load(f)as a:
        y,h,dt,stats=[a[k] for k in ('y','h','dt','stats')]
    c,q,l,p,b=fit(y,h,dt)
    a=fit(y[:,:len(y[0])//2],h,dt)[0]
    z=fit(y[:,len(y[0])//2:],h,dt)[0]
    ok=np.all(q>.5) and np.all(c>0) and np.max(abs(a-z))<.03
    print(f.stem,'speeds',*c.round(5),'half difference',*abs(a-z).round(4),'peak floor',*q.round(3),'low power',*l.round(5),'qualified',ok,flush=True)
    writer.writerow([f.stem,*c,*q,*l,*a,*z,*b,ok,*p.ravel(),max(abs(stats[:,0]))])
if __name__=='__main__':
    with open('scores.csv','w')as o:
        writer=csv.writer(o)
        writer.writerow('file c1 c2 q1 q2 low1 low2 first1 first2 last1 last2 b1 b2 passed'.split()+[f'om{r}_{i}'for r in [1,2]for i in range(1,9)]+['drift'])
        for f in sorted(Path('traces').glob('*.npz')):score(f,writer)
