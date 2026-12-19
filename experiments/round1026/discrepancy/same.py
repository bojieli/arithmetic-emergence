from calc import *
for tag in ('weak','mixed','pure'):
    ix=155+4*np.arange(1,17)
    hold=np.load(tag+'_cache.npz')
    v,D=hold['v'],hold['D']
    def proj(x):
        u=x[ix]
        Q=(u-v*((u*v).sum(1)/(v*v).sum(1))[:,None]).ravel()
        return Q-D@np.linalg.lstsq(D,Q,rcond=None)[0]
    n=np.linalg.norm
    theo=model(tag,.5,.02,4)[1]-model(tag,.5,.02,1)[1]
    for dr in [2.,1.,.5]:
        p=Path(f'{tag}_sphere_{dr}_1.0_0.02.npz')
        if p.exists():
            x=np.load(f'{tag}_{dr}_1.0_0.02.npz')['p']-np.load(p)['p']
            print(tag,dr,'joint RMS',n(proj(x))/np.sqrt(2000),'joint relative error',n(proj(x-theo))/n(proj(x)),'joint fraction',n(proj(x))/n(x[ix]),'gross error',n((x-theo)[ix])/n(x[ix]))
