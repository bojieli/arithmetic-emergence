from lag import *
def main():
    rng=np.random.default_rng(872)
    rows=[];audit=[]
    targets=np.arange(16,81)*tau/8
    for cap,n in [(5,200),(7,100)]:
        masks0=[np.unique(np.minimum(np.r_[0,np.cumsum(rng.integers(1,cap+1,240))],240)) for j in range(n)]
        for k in keys:
            tracks0=[]
            for g in ['0','.0003','-.0003']:
                _,b=get(k,g)
                items=[]
                for j,ids in enumerate(masks0):
                    z,trunc=local(b,ids)
                    x,u,_,power=z
                    count=((u[:-1,None]<targets)&(u[1:,None]>=targets)).sum(0)
                    repeat=sum(count>1)
                    missing=sum(count==0)
                    items.append(None if missing or trunc else z)
                    audit.append(dict(cap=cap,k=k,j=j,g=g,repeat=repeat,missing=missing,truncated=trunc,minpower=min(power),small=min(np.diff(u)),large=max(np.diff(u))))
                tracks0.append(items)
            check=[z for z in audit if z['k']==k and z['cap']==cap]
            print(cap,k,'repeat missing trunc,power,minstep,maxstep',[sum(z[y]for z in check)for y in ['repeat','missing','truncated']],min(z['minpower']for z in check),min(z['small']for z in check),max(z['large']for z in check))
            for how in ['paired','passage','independent']:
                for j in range(n):
                    obs=[p[(j+i)%n if how=='independent' else j]for i,p in enumerate(tracks0)]
                    if any(p is None for p in obs): score=dict(s=np.nan,A=np.nan,H=np.nan,err=np.nan)
                    else: score=estimate(obs,2,10,8,'paired' if how=='paired' else 'passage')
                    rows.append(dict(cap=cap,k=k,j=j,how=how,**score))
                y=rows[-n:]
                e=np.array([z['err']for z in y]);h=np.array([z['H']for z in y])
                print(cap,k,how,'N valid pass curvature err% H med|H-H0| passH',n,sum(np.isfinite(e)),sum(abs(e)<.02),np.round(np.nanpercentile(100*e,[5,50,95]),3),np.round(np.nanpercentile(h,[5,50,95]),4),round(np.nanmedian(abs(h-H0)),4),sum(abs(h/H0-1)<.02),flush=True)
    write('confirm.csv',rows)
    write('audit.csv',audit)
if __name__=='__main__':main()
