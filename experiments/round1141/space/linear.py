"""Second prediction using the full free Gaussian spectrum of R1116."""
from forecast import *
sys.path.insert(0,'../../round1116/timestep')
from free import sample
def free(h,n,N):
    return np.stack([-np.unwrap(np.angle(sample(v,h,.05,n=n,N=N)[1])) for v in (0,.5)])
def projected(pair):
    p,q=pair
    return np.array([1e6*(a.fit(q)/a.fit(p)/a.s-1),1e6*(a.fit(q)/a.fit(np.interp(a.tau,a.t,p))-1)])
def build():
    raw=np.stack([a.wave(j)['phase'] for j in (ref,mov)])
    corrections=[]
    for n,N in [(1150,720),(1150,900)]:
        fine=free(.5,2*n,N)
        coarse=free(1,n,N)
        corr=fine-coarse
        out=raw+corr
        print('n,N',n,N,'lab and matched forecast',projected(out))
        print('worst',a.windows(a.inverse(*out))[:4],a.windows(a.inverse(*out),3000)[:4])
        corrections.append(corr)
    print('pointwise phase change by quadrature',abs(corrections[1]-corrections[0]).max(axis=1))
    np.save('linear.npy',corrections[-1])
if __name__=='__main__':build()
