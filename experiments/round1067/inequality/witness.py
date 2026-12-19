from tracker import *
def witness(e,jitter):
    n,q=947,'m'
    w=Wave(947,e)
    t,y,h,x,v,A,rawx,use,ramp,f=get(n,q,e)
    if jitter:y=y+v*(rawx-x)
    L=(np.mean(w.W(450))-450)
    print('M',e,'jitter',jitter,'1st intercept and slope μtime',1e6*(y[450]-L),1e6*h[450])
    j=274
    ceiling=w.best(t)[1]-t
    print('prefix at 274 slope and raw excess μtime, cmax',1e6*h[j],1e6*(y[j]-ceiling[j]),(ceiling[j]-y[j])/h[j])
    assert h[j]>0 and (ceiling[j]-y[j])/h[j]<100 and h[450]<0 and y[450]>L
    ids=np.arange(830,961)
    short=np.minimum(y,y+100*h)
    broad=(1+e)*np.sqrt(t[ids]**2-(t[ids]-720)**2)-t[ids]
    print('min guaranteed clearance margin for 0≤c≤100 at t≥830',min(short[ids]-broad))
    assert min(short[ids]-broad)>0
    for i in [864,880,903,920]:
        print('second at t, raw intercept and slope μtime',i,1e6*(y[i]-y[450]-L),1e6*(h[i]-h[450]))
    for i,j in [(864,903),(880,920)]:
        a=h[i]-h[450];b=h[j]-h[450]
        lam=a/(a-b)
        assert 0<lam<1
        print(i,j,'weight on latter, unavoidable excess μtime',lam,1e6*((1-lam)*y[i]+lam*y[j]-y[450]-L))
    print('term endpoint margin raw first if c≤0 μtime',1e6*(y[450]-L))
    print('peak post-clearance travel bound at t=830 from .04 age loss',830*np.sqrt(1-((1-.04/830)/(1+e))**2))
if __name__=='__main__':
    for e in [.008,.004]:
        for j in [False,True]:witness(e,j)
