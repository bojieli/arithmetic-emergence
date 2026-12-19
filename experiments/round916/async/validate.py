from projection import *
import itertools
def series(name,rng):
    if name=='stride':
        for i in itertools.permutations(range(5)):
            yield [np.r_[0,t[j+1::5]] for j in i]
        return
    for _ in range(100):
        if name=='swaps':
            h=t[1:].reshape(-1,5).copy()
            for i,a in enumerate(h):
                for j in range(rng.integers(2),4,2):
                    if rng.random()<.5:a[j:j+2]=a[j:j+2][::-1]
            yield [np.r_[0,h[:,i]]for i in rng.permutation(5)]
        else:
            if name=='pair':yield grid('block2',rng);continue
            if name=='holes':
                ok=rng.random(720)>.1
                for j in np.where(~ok)[0]:
                    if j>0 and not ok[j-1]:ok[j]=True
                # alternate retained samples and trim end for even number
                u=t[1:][ok];u=u[:len(u)//2*2]
                h=rng.permuted(u.reshape(-1,2),axis=1)
                yield [np.r_[0,h[:,i]]for i in [0,1,1,1,1]]
                continue
            raise ValueError
def maps(p,cnt):
    # cnt streams have no duplicate arrivals after the shared launch.
    x,y=joined(p[:cnt])
    if not np.all(np.diff(y)>0):return None
    cutoff=min(q[2,-1]for q in p[:cnt])
    ok=x<=cutoff
    x=x[ok];y=y[ok]
    val=[mapped(q,(x,y),8,'map')for q in p]
    w=p[0][0]
    return np.array([interp(q[0],a,w,4)-val[0]for q,a in zip(p[1:],val[1:])])
def go():
    f,r=data();targets=contrast(slopes(t,f[:,1])),contrast(slopes(t,r))
    records=[]
    rng=np.random.default_rng(917)
    for name in ['pair','stride','swaps','holes']:
        cnt=2 if name in ['pair','holes'] else 5
        checkpoints=[]
        for j,ids in enumerate(series(name,rng)):
            assert sum(len(v)-1 for v in ids[:cnt])==len(set(np.concatenate(ids[:cnt])))-1
            p=anchored(ids)
            alias=sum(np.any(np.diff(q,axis=-1)<=0)for q in p)
            out=dict(time=np.nan,timeR=np.nan,timeOK=0,timeR36=np.nan,phase=np.nan,phaseR=np.nan,phaseOK=0,phaseR36=np.nan)
            if not alias:
                z=maps(p,cnt)
                if z is not None:
                    out=scores(z,p[0],ids[0],targets)
                    if j<10:
                        for cut in [300,450,545,610]:
                            sub=[q[:,:np.searchsorted(i,cut)]for i,q in zip(ids,p)]
                            early=maps(sub,cnt);valid=np.isfinite(early)
                            diff=np.max(abs(early-z[:,:early.shape[1]])[valid])
                            assert diff<1e-7
                            checkpoints.append((diff,cut-ids[0][np.flatnonzero(valid.all(axis=0))[-1]]))
            records.append(dict(name=name,j=j,alias=alias,**out))
        rows=[a for a in records if a['name']==name]
        print(name,len(rows),'valid',sum(np.isfinite(a['time'])for a in rows),'pass',sum(a['timeOK']for a in rows),sum(a['phaseOK']for a in rows),'5/50/95 RMS',np.nanpercentile([a['time']for a in rows],[5,50,95]),'median r',np.nanmedian([a['timeR']for a in rows]),'max prefix error, age oldest last estimate',np.max(checkpoints,axis=0),flush=True)
    store('validation.csv',records)
if __name__=='__main__':go()
