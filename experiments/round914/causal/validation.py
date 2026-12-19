from match import *
def main(seed=915):
    f,r=data()
    pred=contrast(slopes(t,f[:,1]))
    rng=np.random.default_rng(seed)
    rows=[]
    for cap in [2,5,0]:
        ids=[np.unique(np.minimum(np.r_[0,np.cumsum(rng.integers(1,cap+1,720))],720))for i in range(100)] if cap else [t[::2],np.r_[0,t[1::2],720]]
        for method in ['charged','oriented']:
            obs=[collect(i,method,0) for i in ids]
            for n in [2,4]:
                for j,p in enumerate(obs):
                    results=[];phasefits=[];count=0;mis=0;lost=0
                    for k in range(1,5):
                        l=(j+k)%100 if cap else 1-j
                        a=p[0];b=obs[l][k]
                        i,h=matches(a[0],b[0])
                        u=ids[j][i];v=ids[l][h]
                        count+=len(i);mis+=sum(u!=v);lost+=len(np.intersect1d(ids[j],ids[l]))-sum(u==v)
                        z=compare(b[:,h],n)[0]-compare(a[:,i],n)[0]
                        results.append(fit(u,z*scale))
                        reg=[]
                        for lo,hi in [(0,100),(100,200),(200,280)]:
                            sel=(u>=tau[lo])&(u<=tau[hi])&np.isfinite(z)
                            reg.append(np.polyfit(a[0,i][sel],z[sel]*1e6,1)[0] if sum(sel)>=3 else np.nan)
                        phasefits.extend(reg)
                    record=dict(cap=cap,method=method,n=n,j=j,accepted=count,mis=mis,lost=lost)
                    for name,vec in [('time',np.ravel(results)),('phase',np.array(phasefits))]:
                        err=np.mean((vec-pred)**2)**.5
                        corr=np.corrcoef(vec,pred)[0,1]
                        record[name]=err
                        record[name+'Pass']=int(err<1 and corr>.8)
                    rows.append(record)
                sub=rows[-len(obs):]
                print(cap,method,n,'time and phase passes',sum(z['timePass']for z in sub),sum(z['phasePass']for z in sub),'mis lost',sum(z['mis']for z in sub),sum(z['lost']for z in sub),'valid',sum(np.isfinite(z['time'])for z in sub),'median valid rms',np.nanmedian([z['time']for z in sub]) if cap else None,np.nanmedian([z['phase']for z in sub]) if cap else None,'median accepted',np.median([z['accepted']for z in sub]))
    store('validation.csv',rows)
if __name__=='__main__':main()
