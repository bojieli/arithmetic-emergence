import sys
from pathlib import Path
sys.path[:0]=['../../round961/species','../../round943/center','../../round941/intrinsic']
from demod import demod,c
from integrate import *
transfer=imp("r961","../../round961/species/transfer.py")
root=Path('../../round969/walk')
T=np.arange(721)
def stem(tag,q):return root/f'{tag}_{q}200_.04_720_2'
@lru_cache(None)
def load(tag,q):return np.load(str(stem(tag,q))+'.npy')
@lru_cache(None)
def summary(tag,q):return np.loadtxt(str(stem(tag,q))+'.txt').reshape(721,2,3,10)[:,0,1]
def trend(tag,q):
    a=summary(tag,q)
    assert max(abs(V.phase(load(tag,q)[:,1])-a[:,6]))<1.e-8
    return demod(a[:,3]/c,a[:,6])[0]
def local(z,a):
    # Solve at each frame for phase match to the nearby isolated complex vector
    k=V.mode(z,2);ref=V.mode(a,2);curve=CubicSpline(T,ref)
    u=T.astype(float)
    for i in range(3):
        y=curve(u)
        r=np.sum(y.conj()*k,1)
        slope=-np.imag(np.sum(curve(u,1).conj()*k,1)/r)
        u+=np.angle(r)/slope
    assert abs(u-T).max()<1
    return u-T
def launch(z,a):
    return CubicSpline(phase(a,'project'),T)(phase(z,'project'))-T
def intrinsic(z,a,q,site,beta):
    c=coord(load('rest','l')[:,site])
    cal={q:(phase(a,'project'),np.column_stack([c,V.features(a)[:,1:]]))}
    ref=interp(*cal[q],phase(z,'project'));x=ref[:,0]
    d=V.features(z)[:,1:]-ref[:,1:]
    g=d@beta
    dc=-cumulative_trapezoid((d*beta)/(1+g[:,None]),x,axis=0,initial=0)
    delta=dc.sum(1)
    inv=CubicSpline(c,T)
    sf=inv(x,1);age=inv(x+delta);raw=inv(x)
    np.divide(age-raw,delta,out=sf,where=abs(delta)>1e-10)
    impact=sf[:,None]*dc
    r=emit(z,q,cal,lambda q:beta)
    assert np.max(abs(r[:,1]-x-delta))<1e-8
    assert np.max(abs(impact.sum(1)-age+raw))<1e-8
    neutral=(z.mean(1)-CubicSpline(T,a.mean(1))(raw))/(1+CubicSpline(T,a.mean(1))(raw))
    return raw-T,age-T,impact,np.column_stack([neutral,d])
def values(tag,q,site):
    a=load('rest',q)[:,site]
    z=load(tag,q)[:,site]
    overlap=CubicSpline(V.phase(a),T)(V.phase(z))-T
    raw,corr,impact,shape=intrinsic(z,a,q,site,coeff(q))
    pooled=intrinsic(z,a,q,site,transfer.weights('lmp','l',5))[1]
    norms=intrinsic(z,a,q,site,transfer.weights('lmp','l',3))[1]
    y=np.column_stack([overlap,local(z,a),launch(z,a),raw,corr,pooled,norms])
    return y*1e6,impact*1e6,shape*1e6
def run(q,site):
    x=trend('rest',q)
    v=np.array([trend(tag,q)-x for tag in ['plus','minus']])
    y,d,s=[np.stack(r) for r in zip(*[values(tag,q,site) for tag in ['plus','minus']])]
    print(q,site,'columns overlap instant launcher R941raw corr pooled norms')
    for lo,hi in [(480,680),(480,580),(580,680),(450,712)]:
        k=T[lo:hi+1]
        w=k-k.mean();w/=np.sum(w*w)
        slope=lambda a:np.einsum('i,ji...->j...',w,a[:,k])
        speed=slope(v)
        pred=-1.e6*speed*speed/(1+np.sqrt(1-speed*speed))
        rate=slope(y);err=rate-pred[:,None]
        odd=(rate[0]-rate[1])/2
        e=err.mean(0)
        print(lo,hi,'v pred',np.round(speed,8),np.round(pred,4),'even error, odd',np.round([e,odd],4),'pass',(abs(e)<2)&(abs(odd)<2))
        if lo==480 and hi==680:
            print('rates',np.round(rate,4),'signed residuals',np.round(err,4),'age bias at 680',np.round(y[:,680],2))
            print('feature rate contributions',np.round(slope(d),4))
            print('mean neutral + shape residuals',np.round(s[:,k].mean(1),5),'rms',np.mean(s[:,k]**2,axis=1)**.5)
            print('change over 480–680',np.round(slope(s),5))
            print('std of speed corr',np.round([np.diff(t[k]).std()for t in v],7))
if __name__=='__main__':
    for q in sys.argv[1]:
        for site in [1,0]:run(q,site)
