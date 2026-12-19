from cone import *
def roots(w,t,y,xmax,upper):
    # Inequalities under downward relaxation of the measured prefix by 1 μtime.
    p=np.minimum(y-1e-6,upper)
    roots=[]
    for left,right,sign in [(-t,xmax,1),(xmax,t,-1)]:
        for j in range(42):
            x=(left+right)/2
            a,b=w.W(t,x)
            ok=sign*(a*b-p**2)>=0
            left=np.where(ok,left,x);right=np.where(ok,x,right)
        roots.append((left+right)/2)
    return roots
def gap(w,t,a,h):
    # For s∈[t,t+h], bounds on both null coordinates by causality and endpoint constraints.
    xm,b=w.best(t)
    l,r=roots(w,t,a,xm,b)
    u0=(t+l)[:-h]; u1=(t+r)[h:]
    v0=(t-r)[:-h]; v1=(t-l)[h:]
    flo=w.F(u0);fhi=w.F(v0)
    for z in [v1]:
        fhi=np.maximum(fhi,w.F(z))
    flo=np.minimum(flo,w.F(u1))
    for i,j,_ in w.knots:
        for p in [i,j]:
            flo=np.where((u0<=p)&(u1>=p),np.minimum(flo,w.F(p)),flo)
            fhi=np.where((v0<=p)&(v1>=p),np.maximum(fhi,w.F(p)),fhi)
    span=(fhi-flo)*w.e/2
    return 1e6*((a[h:]-a[:-h])-h*(1+span)),l,r
def rises(a,h):
    z=np.convolve(a,np.ones(h)/h,'valid')
    d=z-np.minimum.accumulate(z)
    j=d.argmax()
    return d[j],z[:j+1].argmin(),j
def report(n,e,q,w,t):
    data=read(n,e,q)
    stop=len(t)-(8 if n==970 else 0)
    mask=np.arange(stop)
    x,B=w.best(t)
    interval=(t[0],stop-1)
    if n in [945,970]: windows=[(225,375),(440,stop-1)]
    else:windows=[(a,b) for a,b,_ in w.knots]+[(830 if n==947 else 875,stop-1)]
    h0=int(windows[-1][0])
    for i,mode in enumerate('RC'):
        a=data[:,i]
        assert np.min(a-t)>-.04
        err=(a-B)*1e6
        for lo,hi in windows:
            lo=int(lo);hi=int(hi)
            p=slice(lo,hi+1)
            mx=np.argmax(err[p])+lo
            print(n,e,q,mode,'window,peak prefix t',lo,hi,round(err[mx],4),mx)
        z=(a-t)[h0:stop]*1e6
        for h in [1,9,15,31,63]:
            rise,j,k=rises(z,h)
            print(n,e,q,mode,'flat rise μtime,width,starts',round(rise,4),h,h0+j,h0+k)
        if mode=='R' and n==947:continue
        for h in [1,7]:
            g,l,r=gap(w,t,a,h)
            for lo,hi in windows[:-1]:
                lo=int(lo);hi=int(hi)
                j=np.argmax(g[lo:hi-h+1])+lo
                print(n,e,q,mode,'ramp',lo,'h',h,'peak gap, t, Δ(A−t), possible start and end',np.round([g[j],j,1e6*(a[j+h]-a[j]-h),l[j],r[j],l[j+h],r[j+h]],5))
if __name__=='__main__':
    for n in [945,947,970,1062,1066]:
        for e in [.008,.004]:
            w=Wave(n,e)
            for q in 'lmp':
                try:report(n,e,q,w,w.times)
                except FileNotFoundError:continue
