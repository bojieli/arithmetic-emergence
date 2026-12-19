from strict import *
def detect(records,method):
    # Generalize rank to gaps with median step inferred from the reference prefix.
    target=records[0][0]
    x,y=np.concatenate([np.stack((m,w))[:,int(j>0):]for j,(w,m,a) in enumerate(records)],axis=1)
    idx=np.argsort(x);cutoff=min(q[1][-1]for q in records)
    x=x[idx];y=y[idx];ok=x<=cutoff;x=x[ok];y=y[ok]
    # Quantize only if median reference step dominates (known discrete underlying input).
    h=np.median(np.diff(y[:120]))
    c=np.r_[0,np.cumsum(np.rint(np.diff(y)/h) if method=='integer' else np.ones(len(y)-1))]
    unit=(y[119]-y[0])/(c[119]-c[0])
    assert min(np.diff(c))>0
    out=[]
    for j,(w,m,a) in enumerate(records):
        ref=y if j<2 else x
        u=interp(ref,c,a,12)-interp(ref,c,w if j<2 else m,12)
        out.append(interp(w,u,target,4))
    return unit*(out[3]-out[2]-out[1]+out[0])
def main():
    f,r=data();targets=contrast(slopes(t,f[:,1])),contrast(slopes(t,r))
    rng=np.random.default_rng(919)
    rows=[]
    for name in ['four','irreg','holes']:
        for j in range(24 if name=='four' else 100):
            a=t[1:].reshape(-1,4).copy()
            if name=='irreg':
                for v in a:
                    k=rng.integers(3);v[k:k+2]=v[k:k+2][::-1]
            if name=='holes':
                chosen=rng.random(len(t)-1)>.1;u=t[1:][chosen];a=u[:4*(len(u)//4)].reshape(-1,4)
            ids=[np.r_[0,a[:,k]]for k in list(itertools.permutations(range(4)))[j%24]]
            s=[channels(ids,k)for k in range(1,5)]
            alias=any(np.any(np.diff(y)<=0)for q in s for v in q for y in v)
            for mode in ['rank','integer']:
                if alias:
                    rows.append(dict(name=name,method=mode,j=j,timeOK=0,time=np.nan));continue
                z=[detect(q,mode)for q in s]
                rows.append(dict(name=name,method=mode,j=j,**scores(z,s[0][0],ids[0],targets)))
        for mode in ['rank','integer']:
            sub=[q for q in rows if q['method']==mode and q['name']==name]
            print(name,mode,len(sub),sum(np.isfinite(q['time'])for q in sub),sum(q['timeOK']for q in sub),np.nanmedian([q['time']for q in sub]))
if __name__=='__main__':main()
