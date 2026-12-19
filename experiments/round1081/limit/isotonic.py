from compare import *
from tight import trial
from scipy.optimize import isotonic_regression,minimize_scalar
def bound(w,x,u,stride=1):
    t=w.times
    ids=np.arange(0,len(x),stride)
    U,V=w.W(t[ids],x[ids])
    S=np.r_[0.,np.cumsum(np.sqrt(np.diff(U)*np.diff(V))-np.diff(t[ids]))]*1e6
    if stride==1:
        A,R=trial(w,x,12)
        S=np.r_[0.,np.cumsum(A-1+R)]*1e6
    def relax(c):
        e=u[ids]@[1,c]-S
        fit=np.r_[0,np.minimum(0,isotonic_regression(e[1:],increasing=False).x)]
        return np.sqrt(np.mean((e-fit)**2))
    m=minimize_scalar(relax,bracket=(.02,.08),tol=1e-10)
    return np.r_[relax(0),relax(.046),m.fun,m.x]
if __name__=='__main__':
    for label,w,x,u in cases():
        if 'original' in label:continue
        for s in [1,4,8,16,32,60]:
            print(label,s,'min RMS for raw, .046, optimized, c',bound(w,x,u,s).round(5))
