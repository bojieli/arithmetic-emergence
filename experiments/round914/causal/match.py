from compare914 import *
def matches(x,y):
    i=j=0
    pairs=[]
    while i<len(x) and j<len(y):
        if abs(x[i]-y[j])<=.05:
            pairs.append((i,j));i+=1;j+=1
        elif x[i]<y[j]:i+=1
        else:j+=1
    return np.array(pairs).T
def fit(u,z):
    y=[]
    for a,b in [(0,100),(100,200),(200,280)]:
        mask=(u>=tau[a])&(u<=tau[b])&np.isfinite(z)
        if sum(mask)<3:return np.full(3,np.nan)
        y.append(np.polyfit(u[mask],z[mask],1)[0])
    return np.array(y)
def main():
    f,r=data()
    pred=contrast(slopes(t,f[:,1]))
    rng=np.random.default_rng(914)
    out=[]
    for cap in [2,5]:
        ids=[np.unique(np.minimum(np.r_[0,np.cumsum(rng.integers(1,cap+1,720))],720))for i in range(100)]
        obs=[collect(i,'charged',0) for i in ids]
        for method in ['independent','joint','linear']:
            for j,p in enumerate(obs):
                results=[];count=0;mis=0;lost=0
                for k in range(1,5):
                    l=(j+k)%100
                    a=p[0];b=obs[l][k]
                    i,h=matches(a[0],b[0])
                    u=ids[j][i];v=ids[l][h]
                    count+=len(i);mis+=sum(u!=v);lost+=len(np.intersect1d(ids[j],ids[l]))-sum(u==v)
                    if method=='independent':
                        z=compare(b)[0][h]-compare(a)[0][i]
                    else:
                        n=2 if method=='linear' else 4
                        z=compare(b[:,h],n)[0]-compare(a[:,i],n)[0]
                    results.append(fit(u,z*scale))
                z=np.ravel(results)
                err=np.mean((z-pred)**2)**.5
                corr=np.corrcoef(z,pred)[0,1]
                out.append(dict(cap=cap,method=method,j=j,accepted=count,mis=mis,lost=lost,rms=err,corr=corr,passed=int(err<1 and corr>.8)))
            rows=out[-100:]
            print(cap,method,'passes',sum(z['passed']for z in rows),'median counts',np.median([z['accepted']for z in rows]),'total mis lost',sum(z['mis']for z in rows),sum(z['lost']for z in rows),'rms5/50/95',np.nanpercentile([z['rms']for z in rows],[5,50,95]),'r median',np.nanmedian([z['corr']for z in rows]))
    store('match.csv',out)
if __name__=='__main__':main()
