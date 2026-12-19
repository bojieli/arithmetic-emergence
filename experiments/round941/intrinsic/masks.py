from train import *
from pathlib import Path
def inputs(tag,q,n,ids,k=0):
    return iso('l',k)[ids],record(tag,q,k,n)[ids]
def detector(data,q,cal,bias=0.):
    baseline,x=data
    w=phase(baseline,'project')*(1+bias)
    u=phase(x,'project')
    if min(min(np.diff(u)),min(np.diff(w)))<=0:raise ValueError('winding')
    c=interp(cal['l'][0],cal['l'][1][:,:1],w)[:,0]
    z=interp(*cal[q],u)
    d=np.column_stack([z[:,0]-c,V.features(x)[:,1:]-z[:,1:]])
    return c,d
def summary(cc,dd,ids,windows):
    out=[]
    for lo,hi in windows:
        use=(ids>=lo)&(ids<=hi)
        assert min(np.diff(cc[use]))>0
        out.append(obs(cc[use],dd[use]))
    return out
def suite(cases=groups):
    for names,n,qs in cases:
        windows=[(740,900),(900,1072)] if cases==triple else [(540,712),(600,712)]+([(720,900),(900,1072)]if n==1080 else [])
        yield names,n,qs,windows
def trial(cal,gen,common=False,cases=groups):
    result=[];mask=gen(1080) if common else None
    for names,n,qs,windows in suite(cases):
        a=[]
        for name in names:
            b=[]
            for q in qs:
                ids=mask[mask<=n]if common else gen(n)
                c,d=detector(inputs(name,q,n,ids),q,cal)
                b.append(summary(c,d,ids,windows))
            a.append(b)
        result.append((names,qs,np.array(a)))
    return result
def gap(rng,n,k):
    if k==0:return np.arange(n+1)
    if k==-1:return np.r_[0,1+np.flatnonzero(rng.random(n)>.1)]
    return np.unique(np.minimum(np.r_[0,np.cumsum(rng.integers(1,k+1,n))],n))
def main():
    cal=tables(np.arange(1081));rng=np.random.default_rng(941)
    rows=[]
    hist={}
    for names,n,qs,windows in suite():
        for name in names:
            for q in qs:
                ids=np.arange(n+1)
                c,d=detector(inputs(name,q,n,ids),q,cal)
                hist[name,q]=c,d
                for cut in [540,672,720]:
                    cp,dp=detector(inputs(name,q,n,ids[:cut]),q,cal)
                    assert abs(cp-c[:cut]).max()<1e-8 and abs(dp-d[:cut]).max()<1e-8
    def row(tag,j,m):
        result=score(m,coeff)
        rows.append(dict(tag=tag,j=j,raw=result[2,0],res=result[2,1],individual=result[0,1],signed=result[1,1],success=int(result[2,1]<.5*result[2,0])))
    def show(tag):
        x=[z for z in rows if z['tag']==tag]
        print(tag,len(x),sum(q['success']for q in x),'raw, res, indiv, signed',np.round(np.percentile([[q[w]for w in ['raw','res','individual','signed']]for q in x],[5,50,95],axis=0),3),flush=True)
    # Cache memoryless aligned readings only after verifying identical regenerated phases.
    for k in [0,-1,2,3,5]:
        for common in [True,False]:
            tag=f'gap{k}_same{common}'
            for j in range(1 if not k else 100):
                result=[]
                shared=gap(rng,1080,k)
                for names,n,qs,windows in suite():
                    a=[]
                    for name in names:
                        b=[]
                        for q in qs:
                            ids=shared[shared<=n]if common else gap(rng,n,k)
                            c,d=hist[name,q];c=c[ids];d=d[ids]
                            if j==0:
                                cp,dp=detector(inputs(name,q,n,ids),q,cal)
                                assert abs(cp-c).max()<1e-7 and abs(dp-d).max()<1e-7
                            b.append(summary(c,d,ids,windows))
                        a.append(b)
                    result.append((names,qs,np.array(a)))
                row(tag,j,result)
            show(tag)
    for k in [-1,2,3]:
        for j in range(20):
            tag=f'cal{k}'
            ids=gap(rng,1080,k)
            if ids[-1]!=1080:ids=np.r_[ids,1080]
            ref=tables(ids)
            row(tag,j,trial(ref,lambda n:gap(rng,n,2)))
        show(tag)
    v.store('masks.csv',rows)
if __name__=='__main__':main()
