from validate import *
def channels(ids,j):
    out=[]
    for q,(i,k) in enumerate(zip(ids,[0,j,0,j])):
        x=raw(k,'l' if q<2 else 'm')[0]
        w,m=[projected(samples('isolated',s)[i,0])for s in 'lm']
        out.append((w,m,projected(x[i,0])))
    return out
def differential(records,mode,n):
    target=records[0][0]
    x,y=np.concatenate([np.stack((m,w))[:,int(j>0):]for j,(w,m,a) in enumerate(records)],axis=1)
    idx=np.argsort(x)
    cutoff=min(q[1][-1]for q in records)
    x=x[idx];y=y[idx];ok=x<=cutoff;x=x[ok];y=y[ok]
    out=[]
    for j,(w,m,a) in enumerate(records):
        if mode=='phase':
            u=a-(w if j<2 else m)
        elif mode=='merged':
            u=a-w if j<2 else interp(x,y,a,8)-w
        elif mode=='rank':
            ref=y if j<2 else x
            u=(interp(ref,np.arange(len(x)),a,8)-interp(ref,np.arange(len(x)),w if j<2 else m,8))*np.median(np.diff(y[:120]))
        out.append(interp(w,u,target,n))
    return out[3]-out[2]-out[1]+out[0]
def main():
    f,r=data();targets=contrast(slopes(t,f[:,1])),contrast(slopes(t,r))
    rng=np.random.default_rng(918)
    for name in ['2','4','irreg']:
        rows=[]
        for j in range(24):
            if name=='2':
                a=grid('block2',rng)
                ids=[a[0],a[1],a[1],a[0]]
            else:
                a=t[1:].reshape(-1,4).copy()
                if name=='irreg':
                    for v in a:
                        k=rng.integers(3);v[k:k+2]=v[k:k+2][::-1]
                ids=[np.r_[0,a[:,k]]for k in list(itertools.permutations(range(4)))[j]]
            s=[channels(ids,k)for k in range(1,5)]
            for mode in ['phase','merged','rank']:
                for n in [4,8]:
                    if name=='2' and mode!='phase':continue
                    z=[differential(q,mode,n)for q in s]
                    rows.append(dict(mode=mode,n=n,**scores(z,s[0][0],ids[0],targets)))
        for mode in ['phase','merged','rank']:
            for n in [4,8]:
                sub=[u for u in rows if u['mode']==mode and u['n']==n]
                if sub:print(name,mode,n,sum(q['timeOK']for q in sub),np.nanmedian([[q['time'],q['timeR']]for q in sub],0))
if __name__=='__main__':main()
