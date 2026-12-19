import numpy as np
from pathlib import Path
from scipy.optimize import minimize_scalar
import csv,functools
paths=Path('../../round518/breath')
periods={'mixed':707.2311,'pure':731.7946,'weak':1731.77}
@functools.lru_cache(None)
def load(core,mode,sub):
    f=next((paths/f'r503_{sub}').glob(f'{core}_{mode}_*.trace.npz'))
    return dict(np.load(f))
def speed(v,r):
    return abs(v)/np.sqrt(1-r*r) if abs(r)<1 else np.nan
def fit(t,y,d):
    q=(t-t.mean())/np.ptp(t)
    Z=np.vander(q,d+1,increasing=True)
    def ss(X):
        b=np.linalg.lstsq(X,y,rcond=None)[0]
        return np.sum((y-X@b)**2),b
    ss0=ss(Z)[0]
    def score(T,full=False):
        a=2*np.pi*t/T
        val,b=ss(np.column_stack([Z,np.cos(a),np.sin(a)]))
        if full:return 1-val/ss0,np.linalg.norm(b[-2:]),np.sqrt(val/len(t))
        return val
    grid=1/np.linspace(1/300,1/3000,65)
    j=np.argmin([score(T) for T in grid])
    T=minimize_scalar(score,bounds=(grid[max(0,j-1)],grid[min(64,j+1)]),method='bounded',options={'xatol':1e-7}).x
    return T,score
def measure(core,mode,sub,L=200,H=2050,trend=1,stride=1,offset=0,cent=0,relative=True):
    rest=load(core,'rest',sub)
    move=load(core,mode,sub)
    t=np.arange(L+offset,H+1,stride)
    x,amp,ph=('centroid','ac','pc') if cent else ('peak','amp','phase')
    def slope(a):
        z=t-t.mean()
        return z@a[t]/(z@z)
    v=slope(move[x])
    rf=slope(move[ph])/slope(rest[ph])
    cf=speed(v,rf)
    y=np.log(move[amp][t])
    if relative:y-=np.log(rest[amp][t])
    T,score=fit(t,y,trend)
    R2,B,rms=score(T,True)
    T0=periods[core]
    rr=T0/T
    cr=speed(v,rr)
    Z=np.column_stack([np.ones_like(t),t-t.mean(),np.sin(2*np.pi*t/T),np.cos(2*np.pi*t/T)])
    rfmod=np.linalg.lstsq(Z,np.stack([move[ph][t],rest[ph][t]]).T,rcond=None)[0][1]
    cfmod=speed(v,rfmod[0]/rfmod[1])
    return dict(core=core,mode=mode,sub=sub,L=L,H=H,trend=trend,stride=stride,offset=offset,cent=cent,relative=relative,v=v,rf=rf,cf=cf,cfmod=cfmod,T=T,B=B,rms=rms,R2=R2,cycles=np.ptp(t)/T,rr=rr,cr=cr,R2fast=score(T0/rf,True)[0],R2unit=score(T0/np.sqrt(1-v*v),True)[0],R2inf=score(T0,True)[0])
if __name__=='__main__':
    rows=[]
    for core in periods:
        sub=5 if core=='weak' else 4
        for mode in (['kick','slow'] if sub==5 else ['kick','slow','boost']):
            def add(**kw):rows.append(measure(core,mode,sub,**kw))
            for L,H in [(200,2050),(100,2100),(300,2050),(400,2100),(200,1850),(200,1500)]:
                for trend in [1,0,2]:add(L=L,H=H,trend=trend)
            add(relative=False)
            add(cent=1)
            for stride in [2,5,10]:
                for off in range(stride):add(stride=stride,offset=off)
            if core=='mixed':rows.append(measure(core,mode,3,L=200,H=1500))
    with open('fits.csv','w') as f:
        w=csv.DictWriter(f,rows[0].keys());w.writeheader();w.writerows(rows)
