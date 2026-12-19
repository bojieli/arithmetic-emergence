from investigate import *
from itertools import product
from functools import lru_cache
from scipy.linalg import solve
@lru_cache(None)
def props(q):
    d=info(rest(q))
    return np.r_[1,d[2:7]],1-d[1],d[0]
def choices():
    for subset in ['all','norms','carrier','carrier_only','scalar','scalar_diff','scalar_lags']:
        for scale in (['raw'] if subset.startswith('scalar') else ['raw','relative','bound','amplitude']):
            for response in ['none','binding','amp','frequency']:
                for depth in [1,5,9]:
                    if subset in ['scalar_diff','scalar_lags'] and depth==1:continue
                    yield subset,scale,response,depth
def factors(q,option):
    subset,scale,response,depth=option
    amp,depth0,w=props(q)
    f=np.ones(6)
    if scale!='raw':
        f/=amp
        if scale=='physical':f[4:]=1
        f[1:]*={'relative':1,'physical':depth0,'bound':depth0,'amplitude':amp[2]}[scale]
    g={'none':1.,'binding':depth0,'amp':amp[2],'frequency':w}[response]
    take={'all':[0,1,2,3,4,5],'norms':[0,1,2,3],'carrier':[0,2],'carrier_only':[2],'scalar':[0],'scalar_diff':[0],'scalar_lags':[0,2]}[subset]
    idx=np.array([j+6*k for k in range(depth)for j in take if not (j==0 and k==0 and subset in ['scalar_diff','scalar_lags'])])
    return idx,np.r_[np.tile(f,9)[idx],1./g],g
def profile_data(q):
    k='lmp'.index(q)
    arr=[]
    for i,(key,a,p,m) in enumerate(train(q)):
        b=target(key,np.arange(len(a)))
        for sign,z in [(1,p),(-1,m)]:
            for sched in ['dense','random']:
                ix=indices(len(a),sched,120+i+31*k)
                y,H,t=record(a,z,sign*b,ix)
                h=np.column_stack([H[:,:54],t])
                arr.append((group(key),h.T@h/len(h)))
    return np.array([g for g,h in arr]),np.array([h for g,h in arr])
lams=[1.e-8,1.e-6,1.e-4,.01,1.]
def transform(q,A,option):
    idx,f,g=factors(q,option)
    i=np.r_[idx,-1]
    return A[np.ix_(i,i)]*np.outer(f,f)
def coefficient(q,b,option):
    idx,f,g=factors(q,option)
    c=np.zeros(54)
    c[idx]=b*f[:-1]*g
    return c
def loss(A,c):
    v=np.r_[c,-1.]
    return v@A@v
def run(omit):
    src=[q for q in 'lmp' if q!=omit]
    data=[profile_data(q) for q in src]
    avg=[m.mean(0) for g,m in data]
    baseline=('all','raw','none',9)
    fixed=('all','bound','none',9)
    focus=('carrier','bound','none',9)
    lag=('scalar_lags','bound','none',9)
    results={}
    for choice in [baseline,fixed,focus,lag,('all','physical','none',9)]:
        rows=[]
        for lam in lams[:4]:
            error=0
            for k in range(4):
                A=[transform(q,m[g!=k].mean(0),choice) for q,(g,m)in zip(src,data)]
                b=fit(np.mean(A,0),lam)
                for q,(g,m)in zip(src,data):
                    error+=loss(m[g==k].sum(0),coefficient(q,b,choice))
            rows.append((error,lam))
        sc,lam=min(rows)
        B=np.mean([transform(q,m,choice)for q,m in zip(src,avg)],0)
        results[choice]=coefficient(omit,fit(B,lam),choice)
        print(omit,'fixed',choice,lam,np.sqrt(sc/64)*1.e6)
    cases=[]
    for choice in choices():
        A=[transform(q,m,choice)for q,m in zip(src,avg)]
        for lam in lams:
            val=np.array([loss(avg[1-i],coefficient(src[1-i],fit(A[i],lam),choice)) for i in (0,1)])
            cases.append((np.sqrt(val.mean())*1.e6,choice,lam))
    out=list(results.values())
    for scope in ['all','six','carrier']:
        opt=min(row for row in cases if scope=='all' or (row[1][0]=='all'if scope=='six' else row[1][0].startswith('carrier')))
        sc,choice,lam=opt
        B=np.mean([transform(q,m,choice)for q,m in zip(src,avg)],0)
        out.append(coefficient(omit,fit(B,lam),choice))
        print(omit,'best',scope,choice,lam,sc)
    return np.stack(out)
if __name__=='__main__':
    for q in 'lmp':
        print(q,props(q))
        np.save('coeff_'+q+'.npy',run(q))
