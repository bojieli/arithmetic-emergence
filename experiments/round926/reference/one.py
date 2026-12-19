import sys
sys.path.insert(0,'../../round922/latent')
from validate922 import *
from winding import fwd
from scipy.interpolate import CubicSpline
@lru_cache(None)
def donor(k):
    return zeta(np.load(f'../../round840/source/full_{k}200_.04_720_2.npy')[:,0])
def calibration(Z,raw=False):
    z,y=Z
    w,m=[np.unwrap(np.angle(u))for u in Z]
    assert min(np.diff(w))>0 and min(np.diff(m))>0
    C,K=smooth(z,w,w[-1])
    return dict(l=w[:K],m=m[:K],c=(w if raw else C)[:K])
def readings(ids,standard,forward=False):
    sensors=[]
    unwrap=fwd if forward else lambda z:np.unwrap(np.angle(z))
    for j,i in enumerate(ids):
        q='l' if j<2 else 'm'
        r=q if standard=='own' else standard
        w=unwrap(base(r)[i])
        y=np.array([unwrap(zeta(raw(k,q)[0][i,0]))for k in ([0] if j%2==0 else range(1,5))])
        sensors.append((r,w,q,y))
    return sensors
def solve1(sensor,ref):
    labels=[];delta=[]
    for r,w,q,y in sensor:
        if min(np.diff(w))<=0 or np.min(np.diff(y))<=0:return None
        X=interp(ref[r],ref['c'],w,16)
        Y=interp(ref[q],ref['c'],y.ravel(),16).reshape(y.shape)
        good=np.isfinite(X)&np.all(np.isfinite(Y),axis=0)
        x=X[good]
        if len(x)<6 or np.min(np.diff(x))<=0:return None
        labels.append(x);delta.append((Y-X)[:,good])
    g=labels[0]
    parts=[]
    for i,(x,y) in enumerate(zip(labels,delta)):
        parts.append(np.array([interp(x,u,g,4) for u in y]))
    # Keep the original observation positions in scoring interface.
    r,w,q,y=sensor[0]
    x=interp(ref[r],ref['c'],w,16)
    good=np.isfinite(x)&np.all(np.isfinite(interp(ref[q],ref['c'],y.ravel(),16).reshape(y.shape)),axis=0)
    out=np.full((4,len(x)),np.nan)
    out[:,good]=parts[3]-parts[2]-parts[1]+parts[0]
    return out,x
def score1(q,ids,targets):
    empty={x+y:(0 if y=='OK' else np.nan)for x in ['time','phase']for y in ['','R','OK','R36']}
    if q is None:return empty
    z,x=q
    return scores(z,[x],ids[0],targets)
def show(rows):
    print(len(rows),'valid',sum(np.isfinite(r['phase'])for r in rows),'time phase',sum(r['timeOK']for r in rows),sum(r['phaseOK']for r in rows),'rms5/50/95',np.round(np.nanpercentile([r['phase']for r in rows],[5,50,95]),4),'r',round(np.nanmedian([r['phaseR']for r in rows]),5),flush=True)
def main():
    f,r=data();targets=contrast(slopes(t,f[:,1])),contrast(slopes(t,r))
    Z=[donor(q)for q in 'lm']
    for q,z in zip('lm',Z):print('donor',q,'complex discrepancy',max(abs(z-base(q))),'phase discrepancy',max(abs(np.angle(z/base(q)))))
    ref=calibration(Z)
    rng=np.random.default_rng(926)
    rows=[]
    for name in ['four','swap','drop','open','mixed']:
        cuts=[]
        for j in range(24 if name=='four' else 100):
            ids=schedules(name,rng,j)
            assert sum(len(i)-1 for i in ids)==len(np.unique(np.concatenate(ids)))-1
            for k in ['l','m','own','forward']:
                sensors=readings(ids,'l' if k=='forward' else k,k=='forward')
                q=solve1(sensors,ref)
                if j<10 and k=='l' and q is not None:
                    for cut in [360,450,560,620]:
                        u=solve1(readings([i[i<=cut]for i in ids],k),ref)
                        ok=np.isfinite(u[0])
                        err=max(abs((u[0]-q[0][:,:ok.shape[1]])[ok]))
                        assert err<1e-9
                        last=ids[0][np.flatnonzero(ok.all(axis=0))[-1]]
                        cuts.append([err,cut-last])
                rows.append(dict(name=name,j=j,k=k,**score1(q,ids,targets)))
        for k in ['l','m','own','forward']:
            print(name,k,end=' ');show([u for u in rows if (u['name'],u['k'])==(name,k)])
        if cuts:print('prefix error lag',np.max(cuts,axis=0))
    store('results.csv',rows)
if __name__=='__main__':main()
