import sys
sys.path.insert(0,'../../round950/age')
import ages
from integrate import *
from scipy.integrate import solve_ivp
T=np.arange(1081)
def force(u):
    x=min(max((u-225)/150,0),1)
    return x**3*(10+x*(-15+6*x)),.2*x*x*(1-x)**2
@lru_cache(None)
def point(e):
    def rhs(t,state):
        x,v=state[:2]
        p,r=force(t+x);q,s=force(t-x)
        b=-.5*e*(p-q);bx=-.5*e*(r+s);bt=-.5*e*(r-s)
        g=np.sqrt(1-v*v)
        return v,-g*g*(bx+v*bt)/(1+b),b*g-v*v/(1+g),b*g
    sol=solve_ivp(rhs,[0,1080],np.zeros(4),rtol=1e-12,atol=1e-14,max_step=.5,t_eval=T)
    assert sol.success
    return sol.y[2:]*1e6
def trace(q):
    return np.load('finite_'+V.tags[q]+'.npz')
@lru_cache(None)
def finite(q,site,h=1e-7):
    a=trace(q);b=a['rest']
    y=a['mon']+site*(a['grad']+a['move'])
    c=coord(trace('l')['rest'])
    cal={q:(phase(b,'project'),np.column_stack([c,V.features(b)[:,1:]]))}
    nominal=emit(b,q,cal,coeff)
    def read(z):
        return np.column_stack([V.phase(z),emit(z,q,cal,coeff)])
    dp=(read(b+h*y)-read(b-h*y))/(2*h)
    dr=np.stack([CubicSpline(p,T)(p,1)for p in read(b).T],axis=1)
    v=dp*dr
    if site:
        chk=np.load(f'../../round946/impulse/high/{V.tags[q]}_0.5_0.0625_1520.npz')['x'][2,2:,:1081].sum(0)
        print('overlap coefficient max err vs R946',q,np.max(abs(v[:,0]-chk)))
        assert np.max(abs(v[:,0]-a["age"]))<1e-4
        assert np.max(abs(v[:1073,0]-chk[:1073]))<.001
    return v
def actual(q,site,e,n):
    tag=('945/impulse/' if n==720 else '970/coast/')+('high' if e==.008 else 'low')
    a=np.load(ages.path(tag,q,n,site))[:,site]
    if n>720:
        short=np.load(ages.path('945/impulse/high',q,720,site))[:,site]
        print('early max field difference',q,site,np.max(abs(a[:721]-short)))
    y=ages.read_age(a,q,site)
    r=CubicSpline(V.phase(iso(q,site)),T)(V.phase(a))
    z=np.column_stack([(r-T[:n+1])*1e6,y])
    assert np.isfinite(z[:n-7]).all()
    return z
def stats(z,lo,hi):
    i=np.arange(lo,hi+1);v=z[i]
    return np.stack([v.mean(0),np.polyfit(i,v,1)[0],v[-1]])
def show(a):
    return np.round(a,4)
def run(e,n,forecast):
    p,b=point(e)
    print('strength',e,'point and neutral portion 300 375 680 1072',show(point(e)[:,[300,375,680,1072]]))
    for lo,hi in ([(480,680)] if n==720 else [(900,1072)]):
        ref=stats(p,lo,hi)[:,None]
        print('interval',lo,hi,'mean slope end point',show(ref[:,0]))
        for site in (1,0):
            errors=[];model=[];delta=[]
            for q in 'lmp':
                f=e*e*1e6*finite(q,site)
                y=stats(f,lo,hi)
                if forecast:
                    z=e*e*1e6*finite(q,site,5e-8)
                    print('step sensitivity',site,q,show(np.max(abs(f-z),0)))
                    print('forecast',site,q,'rows mean slope end, columns overlap raw corrected',show(y),'bias vs point',show(y-ref))
                    continue
                r=actual(q,site,e,n)
                a=stats(r,lo,hi)
                print('measured',site,q,'mean slope end',show(a),'vs point',show(a-ref),'vs finite',show(a-y))
                print('point residual at 175 300 375 680',show((r-p[:n+1,None])[[175,300,375,680]]))
                if n>720:
                    d=(a-ref)-(stats(r,480,680)-stats(p,480,680)[:,None])
                    print('bias change vs 480-680',show(d))
                if e==.008 and n==720:
                    err=r-4*actual(q,site,.004,n)
                    print('high minus four low',show(stats(err,lo,hi)))
                errors.append(a-ref);model.append(a-y)
            if not forecast:
                rms=lambda x:np.mean(np.square(x),0)**.5
                print('strength and site',e,site,'RMS point',show(rms(errors)),'RMS finite',show(rms(model)))
                print('peak fraction',show(np.max(abs(np.array(errors)[:,0,:]/ref[0,0]),axis=0)),'finite better',rms(model)[0]<rms(errors)[0])
if __name__=='__main__':
    if sys.argv[1]=='historical':
        for e in [.004,.008]:run(e,720,False)
    elif sys.argv[1]=='freeze':run(.008,1080,True)
    elif sys.argv[1]=='future':run(.008,1080,False)
    else:raise ValueError('argument')
