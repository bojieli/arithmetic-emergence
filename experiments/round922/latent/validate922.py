from trial import *
def smooth(z,w,cut):
    h=2
    x=(w[None,:]-w[:,None])/h
    used=np.abs(x)<=5
    i,j=np.where(used)
    u=x[i,j]
    angles=np.column_stack((np.ones(len(w)),np.cos(2*w),np.sin(2*w)))
    T=np.column_stack([angles[j]*u[:,None]**q for q in range(3)])
    # Local quadratic weighted least squares, distance measured only in angle.
    A=T*np.exp(-.5*u[:,None]**2)
    start=np.searchsorted(i,np.arange(len(w)))
    M=np.add.reduceat(A[:,:,None]*T[:,None,:],start,axis=0)
    Y=np.add.reduceat(A/np.abs(z[j,None])**2,start,axis=0)
    coef=np.linalg.solve(M,Y[:,:,None])[:,:3,0]
    a,b,c=coef.T
    assert np.all(a>np.hypot(b,c))
    e=(b+1j*c)/(a+np.sqrt(a*a-b*b-c*c))
    y=np.unwrap(np.angle(z+e*z.conj()))
    assert min(np.diff(y))>0
    return y-y[0],np.searchsorted(w,cut-10)
def sensor(i,j):
    z=base('l')[i]
    w=np.unwrap(np.angle(z))
    m=np.unwrap(np.angle(base('m')[i]))
    a=np.array([projected(raw(k,'l' if j<2 else 'm')[0][i,0]) for k in ([0]if j%2==0 else range(1,5))])
    return z,w,m,a
def merge(sensors):
    if any(np.any(np.diff(u,axis=-1)<=0)for q in sensors for u in q[1:]):return None
    z,w,m=[np.concatenate([q[k][int(i>0):] for i,q in enumerate(sensors)])for k in range(3)]
    order=np.argsort(w);cut=min(q[1][-1]for q in sensors)
    order=order[w[order]<=cut]
    z,w,m=z[order],w[order],m[order]
    if np.any(np.diff(m)<=0) or np.any(np.diff(w)<=0):return None
    C,K=smooth(z,w,cut)
    w=w[:K];m=m[:K];z=z[:K];C=C[:K]
    arrs=[]
    for q in sensors:
        h=np.searchsorted(q[1],w[-1],side='right')
        u=np.searchsorted(w,q[1][:h])
        assert np.array_equal(w[u],q[1][:h])
        arrs.append((u,q[3][:,:h]))
    return (w,m,z,arrs),C
def solve(p,C):
    labels=C[p[-1][0][0]]
    return estimate(p,C,n=16),labels
def run_case(ids,prefix):
    sensors=[sensor(i,j)for j,i in enumerate(ids)]
    merged=merge(sensors)
    if merged is None:return None
    p,C=merged
    z,lab=solve(p,C)
    checks=[]
    if prefix:
        for j in [380,500,600,665]:
            sub=[sensor(i[i<=j],a) for a,i in enumerate(ids)]
            part=merge(sub)
            y,v=solve(*part)
            ok=np.isfinite(y)
            err=np.max(abs(y-z[:,:y.shape[1]])[ok])
            assert err<1e-9
            checks.append((err,j-ids[0][np.flatnonzero(ok.all(0))[-1]]))
    return p,C,z,lab,checks
def schedules(name,rng,j):
    if name in ['swap','four','drop']:return gen(name,rng,j)
    u=t[1:]
    if name=='period':u=u[u%7!=j%7]
    if name=='open':u=u[rng.random(len(u))>.1]
    if name=='mixed':
        g=rng.random(720)>.1
        for a in np.flatnonzero(~g):
            if not all(g[max(a-2,0):a]):g[a]=True
        u=u[g]
    h=u[:len(u)//4*4].reshape(-1,4).copy()
    if name=='mixed':
        for row in h:
            k=rng.integers(3);row[k:k+2]=row[k:k+2][::-1]
    return [np.r_[0,h[:,k]]for k in list(itertools.permutations(range(4)))[j%24]]
def main():
    f,r=data();targets=contrast(slopes(t,f[:,1])),contrast(slopes(t,r))
    rng=np.random.default_rng(923);rows=[]
    for name in ['four','swap','drop','open','period','mixed']:
        checks=[]
        for j in range(24 if name=='four' else 100):
            ids=schedules(name,rng,j)
            assert sum(len(i)-1 for i in ids)==len(np.unique(np.concatenate(ids)))-1
            result=run_case(ids,j<10)
            if result is not None:
                p,C,z,lab,pre=result
                checks.extend(pre)
            for how in ['ellipse','raw','rank']:
                score={x+y:(0 if y=='OK' else np.nan)for x in ['time','phase']for y in ['','R','OK','R36']}
                if result is not None:
                    if how=='ellipse':v,x=z,lab
                    elif how=='raw':v,x=solve(p,p[0])
                    else:v,x=solve(p,np.arange(len(C))*np.median(np.diff(p[0][:120])))
                    score=scores(v,[x],ids[0][:len(x)],targets)
                rows.append(dict(name=name,j=j,nobs=sum(len(i)-1 for i in ids),gap=max(max(np.diff(i))for i in ids),method=how,**score))
        for how in ['ellipse','raw','rank']:
            sub=[u for u in rows if u['name']==name and u['method']==how]
            print(name,how,len(sub),'valid',sum(np.isfinite(u['phase'])for u in sub),'time,phase passes',sum(q['timeOK']for q in sub),sum(q['phaseOK']for q in sub),'phase rms5/50/95',np.round(np.nanpercentile([q['phase']for q in sub],[5,50,95]),4),'corr median',round(np.nanmedian([q['phaseR']for q in sub]),5),'R36',round(np.nanmedian([q['phaseR36']for q in sub]),5),'max gap',max(u['gap']for u in sub),flush=True)
        if checks:print('max error and lag',np.max(checks,axis=0))
    store('validation.csv',rows)
if __name__=='__main__':main()
