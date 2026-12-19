import numpy as np,glob,csv
from pathlib import Path
from scipy.interpolate import RectBivariateSpline,CubicSpline
from scipy.integrate import cumulative_trapezoid
from functools import lru_cache
DATA=np.load('sample.npz')
P=Path('../../round504/gradient')
t=np.arange(900,1101,4)
r=np.arange(36,93,2.)
T=np.arange(800,1101,4)
def loc(x):
    return (x-x.mean())/sum((x-x.mean())**2)
wt=cumulative_trapezoid(np.eye(len(t)),t,axis=0,initial=0).T@loc(t)
def proj(lo,hi,d):
    mask=(r>=lo)&(r<=hi)
    out=np.zeros(len(r))
    out[mask]=np.linalg.pinv(np.vander((r[mask]/hi)**2,d//2+1,increasing=True))[0]
    return out
@lru_cache(None)
def spl(key):
    z=DATA['z'+key.split('_')[4]]
    return RectBivariateSpline(T,z,DATA[key])
def samples(key,side):
    tag,_,_,_,h,dt,_=key.split('_')
    self=tag[side]*2+'_0_0_rest_'+h+'_'+dt+'_1100'
    obs=np.load(P/'compact'/(key+'_'+str(side)+'.npz'))
    x,v=obs['x'][t,None],obs['v'][t,None]
    me=loc(t)@(obs['phi'][t]-obs['rest'][t])/(loc(t)@obs['rest'][t])
    gamma=1/np.sqrt(1-v*v)
    u=spl(key)
    pair=(u.ev(t[:,None],x+r)+u.ev(t[:,None],x-r))/2
    iso0=CubicSpline(DATA['z'+h],DATA[self+'_initial'])
    iso=spl(self)
    raw=pair-iso0(r)
    e=raw@proj(56,90,4)
    a=(1+e[:,None])
    p=a*gamma*r
    init=pair-a*iso0(p)
    tau=(t-900)*0.+t*(1+e.mean())
    ev=pair-a*iso.ev(tau[:,None],p)
    coeval=pair-a*iso.ev(t[:,None],p)
    return me,1/gamma,dict(raw=raw,init=init,ev=ev,coeval=coeval)
def main():
    table=[]
    with open('pred.csv','w') as out:
        wr=csv.writer(out);wr.writerow('key side mode lo hi degree rate_ppm predicted_ppm residual_ppm'.split())
        for key in sorted(DATA.files):
            if '_220_' not in key:continue
            for side in (0,1):
                if not (P/'compact'/(key+'_'+str(side)+'.npz')).exists():continue
                me,inv,variants=samples(key,side)
                for mode,W in variants.items():
                    z=wt@((1+W)*inv-1)
                    for lo,hi in [(56,90),(44,78),(52,84),(60,92)]:
                        for degree in [4,6,8]:
                            y=z@proj(lo,hi,degree)
                            wr.writerow([key,side,mode,lo,hi,degree,1e6*me,1e6*y,1e6*(me-y)])
    with open('pred.csv') as f:
        rows=list(csv.DictReader(f))
    for tag in ['aa','ab','cb','db']:
        for side in ['0','1']:
            print('tag side',tag,side,'residuals by aperture × degree')
            for mode in variants:
                q=[a for a in rows if a['side']==side and a['key'].startswith(tag) and '_pair_2_0.1' in a['key'] and a['mode']==mode]
                v=np.array([float(a['residual_ppm']) for a in q]).reshape(-1,4,3)
                print(mode,'means',v.mean(0).round(2),'sd',v.std(0)[0].round(2))
if __name__=='__main__':main()
