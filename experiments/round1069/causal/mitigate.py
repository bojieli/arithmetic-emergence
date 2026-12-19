from study import *
from scipy.integrate import cumulative_trapezoid as integ
def inferred(x,table,monitored):
    p=phase(x)if monitored is None else monitored
    t,r=lookup(table,p).T
    v=x.reshape(-1,25,5)@carrier
    h=np.linalg.norm(v,axis=1)/(1+x.mean(1))-r
    return t+.046*integ(h,t,initial=0)
def assess(r,q,name):
    a,x=load(r,q,name,1)
    lo,hi=cases[r][2:]
    T=build_table(a)
    dense=inferred(x,T,None)
    full=1e6*(dense-np.arange(len(x)))
    for kind in ['phase','random','wide','alternate','4','cycle','16']:
        for seed in range(1069,1089 if kind in ['phase','wide','random'] else 1070):
            ix=schedule(x,kind,seed)
            # force readings at both independent evaluator endpoints
            ix=np.unique(np.r_[ix,lo,hi])
            h=phase(x[ix])
            p=phase(x)[ix]
            # Monitor cumulative winding (one bit per gap suffices when <3π).
            turns=np.rint((np.diff(p)-np.diff(h))/(2*np.pi))
            assert np.min(turns)>=0 and np.max(turns)<=1
            m=np.r_[0,np.cumsum(np.diff(h)+turns*(2*np.pi))]
            assert np.max(abs(m-p))<1e-9
            out=inferred(x[ix],T,m)
            diff=(out-dense[ix])*1e6
            i=(ix>=lo)&(ix<=hi)
            vals=(out[ix>=0]-ix)*1e6
            d=full[lo:hi+1]
            ref=np.trapezoid(d)/(hi-lo)
            w=out[i]
            eventmean=np.trapezoid(vals[i],w)/(w[-1]-w[0])
            yield kind,r,q,name,seed,np.mean(diff**2)**.5,max(abs(diff)),vals[i].mean()-d.mean(),eventmean-ref,np.trapezoid(full[ix[i]],ix[i])/(hi-lo)-ref
if __name__=='__main__':
    z=[y for r in cases for name in (['high']if r==970 else ['high','low'])for q in 'lmp' for y in assess(r,q,name)]
    for kind in ['phase','random','wide','alternate','4','cycle','16']:
        group=[v for v in z if v[0]==kind]
        X=np.array([v[5:]for v in group])
        print(kind,'max abs RMS, peak, plain mean, age weighted mean, dense values at sparse ticks t weighted',np.max(abs(X),0).round(4),'worst rms',group[np.argmax(X[:,0])][:5])
        for r in cases:
            x=np.array([v[5:] for v in group if v[1]==r])
            print(r,np.max(abs(x),0).round(4))
