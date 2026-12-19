from passage import *
def local(b,idx):
    x=(np.arange(b.shape[2])-b.shape[2]//2)*.5
    c=0.;out=[];truncated=0
    for i in idx:
        clip=abs(c-x)<=24
        y=b[i][:,clip].T.astype(float)
        p=y.var(axis=1);z=x[clip]
        boundary=c
        for _ in range(6):
            if abs(boundary-c)>8:truncated+=1
            w=p*np.clip((16-abs(z-c))/4,0,1)
            c=(z@w)/w.sum()
        a=np.arange(-2,4)+int(np.floor((c-z[0])*2))
        assert min(a)>=0 and max(a)<len(z)
        U=z[a,None]-z[a][None,:]
        np.fill_diagonal(U,1)
        W=(c-z[a])[None,:]/U
        np.fill_diagonal(W,1)
        out.append(np.r_[c,W.prod(axis=1)@y[a]])
    return oriented(np.array(out)),truncated
def main():
    rng=np.random.default_rng(871)
    validation=[np.unique(np.minimum(np.r_[0,np.cumsum(rng.integers(1,6,240))],240))for j in range(100)]
    rows=[]
    for k in keys:
        banks=[get(k,g)[1]for g in ['0','.0003','-.0003']]
        for panel,rr in [('primary',[ids for end,rep,ids in masks()if end==240]),('transfer',validation)]:
            for rep,ids in enumerate([t]+rr):
                zv=[local(b,ids)for b in banks]
                obs=[z for z,r in zv]
                trunc=sum(r for z,r in zv)
                for lo,hi in [(3,9),(2,10)]:
                    for n in [1,8]:
                        for how in ['passage','paired','all']:
                            rows.append(dict(k=k,panel=panel,rep=rep-1,truncated=trunc,lo=lo,n=n,how=how,**estimate(obs,lo,hi,n,how)))
            z=[q for q in rows if q['panel']==panel and q['k']==k]
            print(k,panel,'max clipped',max(q['truncated']for q in z))
            for lo in [3,2]:
                for n in [1,8]:
                    for how in ['passage','paired','all']:
                        q=[w for w in z if (w['lo'],w['n'],w['how'])==(lo,n,how)]
                        err=np.array([w['err']for w in q[1:]])
                        print(lo,n,how,round(q[0]['H'],5),round(100*q[0]['err'],3),np.round(np.percentile(err*100,[5,50,95]),2),sum(abs(err)<.02))
    write('lag.csv',rows)
if __name__=='__main__':main()
