import sys
sys.path.insert(0,'../../round815/disorder')
from ensemble import *
def line(b,h):
    gap=4*b.min()*(np.sin(np.pi/len(b))/h)**2
    assert gap>max(mass)
    a=1/(1/b).mean(0)
    z=np.cumsum(a/b-1,axis=0)
    z-=z.mean(axis=0)
    t=h*h
    E=np.mean(z*(z@M))
    A=a.mean()
    get=lambda v:operator(b,h,v[:,0]@M@v[:,0],v)
    K=get(Vblocks[0])[0,0]
    top=np.linalg.eigvalsh(get(Vblocks[-1]))
    s=np.sqrt(K)
    q=2*max(mass)-1
    pred=A-q*t*E
    weak=A-q*(K-A)
    assert A<=K+1e-10 and K<=A+t*E+1e-10 and top.mean()<=pred+1e-10
    assert top.min()>0
    return np.array([gap,s,np.sqrt(A),t*E,1-np.sqrt(weak/K),1-np.sqrt(pred/K),1-np.sqrt(top.mean()/K),1-np.sqrt(top.min()/K),1-np.sqrt(top.max()/K)])
if __name__=='__main__':
    np.set_printoptions(precision=10,linewidth=200)
    for v in Vblocks:
        mu=v[:,0]@M@v[:,0]
        m=v.shape[1]
        test=(M-mu*np.eye(N))*(v@v.T)*(N/m)
        assert abs(test-(1-2*mu)*M).max()<1e-11
    print('every projector identity passes')
    print('distinct assignment rows',len(np.unique(T,axis=0)))
    print('h gap neutral uncoupled tE bound_K bound_tE top_rms_gap top_slowest_gap top_fastest_gap')
    for r in [769,770,771]:
        tab=table(r)[1]
        for h in [.001,.005,.01,.02,.04]:
            if 4*tab.min()*(np.sin(np.pi/len(tab))/h)**2>max(mass):
                print(r,h,*line(tab,h))
    paths=np.loadtxt('../../round815/disorder/bridges125.txt',int)
    z=np.array([line(T[path],.02) for path in paths])
    np.savetxt('bridges.txt',z)
    print('32 R815 bridges h=.02 column min median max')
    print(np.quantile(z,[0,.5,1],axis=0))
