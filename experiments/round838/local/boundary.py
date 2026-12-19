from kicked import *
from events import angle
def offsets(f,ts):
    a,z,p,*_=record(*f)
    for trial,t in enumerate(ts):
        x=a[t,2:127]
        r=ticks(x)
        w=np.r_[0.,np.cumsum(angle(z[t[1:]],z[t[:-1]]))]
        for end in [200,240]:
            n=np.searchsorted(t,end)
            for method,val in [('mass',w[n]),('plane',r[n,1]),('all',r[n,0])]:
                err=val-p[end]
                yield dict(tag=f[0],g=f[1],k=f[2],trial=trial,end=end,method=method,
                    err=err,wrong=float(np.floor(val/(2*np.pi))!=np.floor(p[end]/(2*np.pi))),
                    boundary=np.ceil(p[end]/(2*np.pi))*2*np.pi-p[end],pWrong=min(1.,abs(err)/(2*np.pi)))
if __name__=='__main__':
    rng=np.random.default_rng(804)
    ts=masks(5,rng)
    rows=[r for f in cases for r in offsets(f,ts)]
    for j in (200,240):
        for m in ['mass','plane','all']:
            print(j,m,'tag count errors, mean absolute endpoint error, probability of different count for a uniform registration')
            for k in ['weak','mixed','pure','*']:
                r=[q for q in rows if q['end']==j and q['method']==m and (q['tag']==k or k=='*')]
                print(k,sum(q['wrong']for q in r),np.mean([abs(q['err']) for q in r]),np.mean([q['pWrong']for q in r]))
            if m=='plane':
                for f in cases:
                    r=[q for q in rows if q['end']==j and q['method']==m and (q['tag'],q['g'],q['k'])==f]
                    if sum(q['wrong']for q in r)>0:print(f,r[0]['boundary'],np.mean([q['err']for q in r]))
