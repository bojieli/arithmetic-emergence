from alias import *
from scipy.interpolate import CubicSpline
from stress import tests
def refine(c,x,t0,d0,g0,r=1,fit_drift=True):
    # Shift a measured trace relative to its nominal stencil; evaluate local cubic profile.
    n=len(x)
    idx=np.arange(n)
    xt=CubicSpline(idx,x)
    init=[d0,0.,0.]
    M=c.raw[:,t0:t0+n,r]
    B=M.reshape(4,-1)
    def obj(z,loss=True):
        d,s,w=z
        y=xt((idx-s)/(1+w/n))[:,r].ravel()
        A=(c.weights(d)@B).reshape(len(y),15)
        params=np.linalg.lstsq(A,y,rcond=None)[0]
        return (A@params-y)*1e6 if loss else params
    result=least_squares(obj,init,bounds=([250,-2,-2 if fit_drift else -1e-12],[305,2,2 if fit_drift else 1e-12]))
    d,s,w=result.x
    g=obj(result.x,False)[0]
    tv=xt((idx-s)/(1+w/n))
    l,h,b,y=fit(c,c.context(tv,t0,2),d,g,True)
    return l,h,d,g,s,w/n
if __name__=='__main__':
    c=Fit()
    results={}
    for key,x,t,D,L,R,g in tests():
        if key[2]+key[3] or key[0]>.25:continue
        for r in [1,slice(None)]:
            l,h,d,q,s,w=refine(c,x,t,278,1,r)
            results.setdefault((key[:2],str(r)),[]).append([s-key[0],w-key[1],d-D,max(abs(l-L),abs(h-R)),q/g-1])
    for key,v in results.items():
        a=np.abs(v)
        print(key,'max',np.max(a,axis=0),'median',np.median(a,axis=0))
