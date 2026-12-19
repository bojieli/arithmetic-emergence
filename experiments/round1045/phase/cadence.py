from phase import *
def score(n,q):
    X,d=records(n,q)
    z=X[:,:,1]
    t=np.arange(z.shape[1]);ret=n in long
    def quantify(a,t):
        C=np.array([components(y)[0]for y in a])
        v=np.array([stat(age(x,C[0],t),t,ret) for x in C[1:]])
        return pair(v)[:,:3].ravel()
    print(n,q,'stride, odd H P H−P then even H P H−P')
    print(1,quantify(z,t))
    for k in [2,3,4,5,6]:
        ix=np.arange(0,len(t),k)
        assert max(np.max(abs(components(x)[0][ix,1]-components(x[ix])[0][:,1]))for x in z)<1e-8
        print(k,quantify(z[:,ix],t[ix]))
    # matched time grid L=1/2 and 1/4 by cubic interpolation on two charts
    def up(y,high,chart):
        a=components(y)[0][:,1]
        if chart=='raw':a*=0
        if chart=='linear':a=t*(a[-1]/t[-1])
        return CubicSpline(t,y*np.exp(-1j*a[:,None]),axis=0)(high)*np.exp(1j*CubicSpline(t,a)(high)[:,None])
    for chart in ['raw','linear','ray']:
        high=np.arange(0,t[-1]+.001,.25)
        X=np.array([up(u,high,chart) for u in z])
        C=np.array([components(y)[0][::4] for y in X])
        v=np.array([stat(age(x,C[0],t),t,ret) for x in C[1:]])
        print(chart,pair(v)[:,:3].ravel())
if __name__=='__main__':
    np.set_printoptions(precision=4,linewidth=160,suppress=True)
    for n in [998,985,990,1021,969,1006,1018,1041]:
        for q in ('lmp' if n in [985,998,969] else 'p'):
            try:score(n,q)
            except FileNotFoundError:pass
