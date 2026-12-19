from strict import *
def sigmoid(v,n):
    return np.column_stack([np.sin(2*v*j) for j in range(1,n+1)]+[np.cos(2*v*j)-1 for j in range(1,n+1)])
def smoothed(x,y,n=2):
    # calibrate relative phase modulation on the first 12 W cycles before arrival
    use=y<24*np.pi
    B=np.column_stack([np.ones(len(y)),x,sigmoid(x,n),sigmoid(y,n)])
    beta=np.linalg.lstsq(B[use],y[use],rcond=None)[0]
    return y-sigmoid(y,n)@beta[-2*n:]
def differential2(records,mode,n):
    target=records[0][0]
    x,y=np.concatenate([np.stack((m,w))[:,int(j>0):]for j,(w,m,a) in enumerate(records)],axis=1)
    idx=np.argsort(x);cutoff=min(q[1][-1]for q in records)
    x=x[idx];y=y[idx];ok=x<=cutoff;x=x[ok];y=y[ok]
    out=[]
    coord=smoothed(x,y,mode)
    for j,(w,m,a) in enumerate(records):
        ref=y if j<2 else x
        u=interp(ref,coord,a,8)-interp(ref,coord,w if j<2 else m,8)
        out.append(interp(w,u,target,n))
    return out[3]-out[2]-out[1]+out[0]
def main():
    f,r=data();targets=contrast(slopes(t,f[:,1])),contrast(slopes(t,r))
    rng=np.random.default_rng(918)
    for name in ['4','irreg']:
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
            for mode in [1,2,4]:
                for n in [4,8]:
                    if name=='2' and mode!='phase':continue
                    z=[differential2(q,mode,n)for q in s]
                    rows.append(dict(mode=mode,n=n,**scores(z,s[0][0],ids[0],targets)))
        for mode in [1,2,4]:
            for n in [4,8]:
                sub=[u for u in rows if u['mode']==mode and u['n']==n]
                if sub:print(name,mode,n,sum(q['timeOK']for q in sub),np.nanmedian([[q['time'],q['timeR']]for q in sub],0))
if __name__=='__main__':main()
