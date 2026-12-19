from rate import *
for p in ('ab','cb'):
 w=np.polyfit(np.arange(900,1101),reference(p[0],2,.1,1100)[900:],1)[0]
 def slope(j,kind):
    job=(p,220,j,kind,2,.1,1100)
    if not Path(name(job)).exists():return np.nan
    X,V,phi,*_=observe(job,-1,40)
    return np.polyfit(np.arange(900,1101),phi[900:],1)[0]/w*1e6
 zero=slope(0,'none')
 def signal(kind):return np.array([slope(j,kind)-zero for j in (0,1,2,-2,-1)])
 base=signal('only')
 for k,s in [('only',1),('negative',-1),('half',.5),('twice',2)]:
    x=signal(k)
    if np.isfinite(x).all():print(p,k,'mean sd meanDiff sdDiff maxDiff',*np.round([x.mean(),x.std(),(x-s*base).mean(),(x-s*base).std(),max(abs(x-s*base))],5),flush=True)
