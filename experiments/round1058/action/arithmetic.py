from test import *
sys.path[:0]=['../../round996/neutral','../../round1045/phase']
from phase import data,components,age,pair,folders,long
from forecast import interp
folders[1056]='screen'
if 1056 not in long:long.append(1056)
@lru_cache(None)
def wave(n,s):
    root={998:'996/neutral',1006:'1003/screen',1018:'1011/project',1056:'1003/screen',1041:'1040/closure'}[n]
    base=Path('../../round'+root)
    if n==1041:return np.load(base/('m1.npy'if s=='plus'else 'm-1.npy'))
    return np.fromfile(base/f'998{s}.dat').reshape(961,13,125).mean(2)
@lru_cache(None)
def state(n,q,s):
    z,d=data(n,q,s)
    a=np.loadtxt(f'../../round{n}/{folders[n]}/{s}_{q}200_.04_960_2.txt').reshape(961,2,3,10)[:,0,1]
    return trend(a[:,3]/c,a[:,6]),components(z[:,1])[0]
def estimate(n,q,width=45,d=2):
    r,cal=state(998,q,'rest')
    t=np.arange(961)
    f=lambda x:savgol_filter(x,width,4)
    v=lambda x:savgol_filter(x,width,4,deriv=1)
    avg=lambda x:integ(x,initial=0)[880:].mean()*1e6
    def solve(s):
        x,z=state(n,q,s)
        m=wave(n,s)
        u=f(x)
        g=interp(m[:,:11],u*c)
        K=avg(np.sqrt((1-v(x)**2)/(1-v(r)**2))-1)
        B=avg(g)
        H,P=age(z,cal,t)[880:,:2].mean(0)*1.e6
        # weak motion residual moments on measured test paths with arbitrary end velocity
        ids=np.nonzero(np.isin([-16,-8,-4,-2,-1,0,1,2,4,8,16],np.arange(-2,3)*d))[0]
        a=np.polynomial.polynomial.polyfit(np.arange(-2,3)*d,m[:,ids].T,4)
        grad=c*sum(j*a[j]*(u*c)**(j-1) for j in range(1,5))
        return np.array([B,K,H,P,H-K-B,P-K-B]),x-r,grad
    Z,X,G=map(np.array,zip(*[solve(s) for s in ['plus','minus']]))
    x=pair(X)[0];g=pair(G)[0]
    # For each incident edge integrate against compact sin^4 functions to eliminate endpoint terms
    def coupling(tau):
        h=92; w=np.pi/(2*h)
        i=t-tau;ix=np.abs(i)<h
        a=np.cos(w*i[ix])
        return -np.sum(x[ix]*(12*a*a-16*a**4)*w*w)/np.sum(g[ix]*a**4)
    return pair(Z),np.array([coupling(j)for j in [238,446,655]])
if __name__=='__main__':
    np.set_printoptions(precision=5,suppress=True,linewidth=150)
    for q in 'lmp':
        base,mp=estimate(998,q)
        print('998',q,'edges',mp,'odd/even B K H P residuals',base)
        for n in [1056 if q=='m' else 1006,1018,1041]:
            try:V,p=estimate(n,q)
            except FileNotFoundError:continue
            d=V-base
            print('new',n,q,'edges',p,'B K H P residuals',V)
            print('increments',d,'q odd & even H P', (d[:,2:4]-d[:,1:2])/np.where(abs(d[:,:1])>100,d[:,:1],np.nan))
    for q in 'lmp':
        for d in [2,4,8]:
            for w in [31,45,65]:
                V,p=estimate(998,q,w,d)
                print('control',q,d,w,p,'B K even',V[1,:2])
