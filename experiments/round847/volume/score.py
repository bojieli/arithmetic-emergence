"""R847 matched carrier and centroid analysis. Run from this directory."""
from pathlib import Path
from bank import open_bank
import sys,csv
import numpy as np
sys.path.insert(0,'../../round841/models')
from model import U, laws, V, run, measurement, path as oldpath
from functools import lru_cache
# All volumes order: kinetic then displacement, increasing R.
core=['axis','K40','K55','K65','D40','D55','D65']
columns=dict(zip(core,[1,136,138,140,142,144,146]))
columns.update(charge=127,mass=133)
modes=['0','.25','.40','.48']
windows=[(40,200),(60,180)]
t=np.arange(241)
def write(filename,rows):
    if not rows:return
    with open(filename,'w') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys())
        w.writeheader();w.writerows(rows)
def slope(y,lo,hi):
    a=t[lo:hi+1]-(lo+hi)/2
    return (a@y[lo:hi+1])/(a@a)
def sample(bank,centers):
    # Vectorized 6-point Lagrange interpolation along the axial samples.
    assert bank.shape==(len(centers),125,721)
    q=centers/.5+360
    j=np.floor(q).astype(int)
    idx=j[:,None]+np.arange(-2,4)
    assert idx.min()>=0 and idx.max()<721
    vals=bank[np.arange(len(j))[:,None],:,idx].astype(float)
    weights=np.ones_like(idx,dtype=float)
    for k in range(6):
        for l in range(6):
            if k!=l:weights[:,k]*=(q-idx[:,l])/(k-l)
    return np.einsum('nt,ntc->nc',weights,vals)
def phase(y):
    p,diag=run(y@V,24)
    step=np.diff(p[23:])
    return p,dict(minFit=diag[:,0].min(),minOverlap=diag[:,1].min(),minStep=step.min(),maxStep=step.max(),
              valid=int(diag[:,0].min()>=.8 and diag[:,1].min()>=.8 and step.min()>0 and step.max()<np.pi))
@lru_cache(None)
def anchor():
    v,r,_=measurement(oldpath('weak','.50'),oldpath('weak','0'),40,200)
    return {n:inv(r)/(v/U)**2 for n,(_,inv) in laws.items()}
def predict(v):
    return np.sqrt(1-(v/U)**2)
def residuals(v,r):
    return dict(fixed=r-predict(v),**{n:r-F(anchor()[n]*(v/U)**2) for n,(F,inv) in laws.items()})
def data(mode):
    name=f'balanced_{mode}_.02_0_240'
    file=Path(name+'.txt')
    bankfile=Path(name+'.npy')
    if not (file.exists() and bankfile.exists()):return None
    a=np.loadtxt(file)
    assert a.shape==(241,148) and np.array_equal(a[:,0],t)
    assert np.all(np.isfinite(a))
    old=oldpath('weak','0') if mode=='0' else Path('../../round844/speed')/file
    b=np.loadtxt(old)
    assert b.shape==(241,136)
    diff=np.max(abs(a[:,:136]-b))
    assert diff<=1e-7,(mode,'archive mismatch',diff)
    bank=open_bank(bankfile)
    assert bank.dtype==np.float32 and np.all(np.isfinite(bank))
    axis=sample(bank,a[:,1])
    err=np.max(abs(axis-a[:,2:127]))
    assert err<1e-7,(mode,'axis interpolation',err)
    p0,_=phase(a[:,2:127])
    p1,_=phase(axis)
    retained=np.nan
    if Path(name+'.log').exists():
        y=np.loadtxt(name+'.log',usecols=(4,))
        if len(y)==2:retained=y[-1]/y[0]
    checks=dict(k=mode,archive=diff,axis=err,angle=np.max(abs((p0-p1)[40:])),retention=retained)
    print('checks',checks,flush=True)
    tracks={}
    for key,col in columns.items():
        c=a[:,col]
        x=sample(bank,c)
        p,d=phase(x)
        tracks[key]=(c,p,d)
    return tracks,checks
def analyze(mode,moving,rest,lo,hi):
    def rate(y):return slope(y,lo,hi)
    v0=rate(moving['axis'][0])
    w0=rate(rest['axis'][1])
    r0=rate(moving['axis'][1])/w0
    for key in columns:
        c,p,d=moving[key]
        v=rate(c)
        w=rate(rest[key][1])
        r=rate(p)/w
        pred0=predict(v0);pred=predict(v)
        dv=v-v0
        # For a local phase ω_lab t − k z, changing path changes the
        # observed phase rate by −k Δv, normalized by resting phase rate.
        linear=-v0*dv/(U**2*pred0)
        full=residuals(v,r)
        prior=residuals(v,r0)
        yield dict(k=mode,lo=lo,hi=hi,tracker=key,v=v,dv=dv,wrest=w,ratio=r,delta=r-r0,
                   predDelta=pred-pred0,tangent=linear,linearErr=r-r0-linear,
                   maxDx=max(abs(c[lo:hi+1]-moving['axis'][0][lo:hi+1])),
                   **full,**{'vOnly_'+k:q for k,q in prior.items()},
                   **d,restValid=rest[key][2]['valid'])
def spread(rows,lo,hi,mode):
    rr={q['tracker']:q for q in rows if q['k']==mode and q['lo']==lo and q['hi']==hi}
    for group,keys in [('main',core),('volumes',core[1:]),('axial',['axis','mass','charge']),('all',list(columns))]:
        a=[rr[key]for key in keys]
        for name in ['fixed',*laws]:
            old=np.ptp([q['vOnly_'+name] for q in a])
            new=np.ptp([q[name] for q in a])
            yield dict(k=mode,lo=lo,hi=hi,group=group,law=name,vSpan=np.ptp([q['v']for q in a]),
                       vOnlySpan=old,matchedSpan=new,remaining=new/old if old>0 else np.nan,halved=int(2*new<=old))
def main():
    print('Original R806 40–200 W boost scales',anchor())
    records={m:data(m)for m in modes}
    write('checks.csv',[v[1] for v in records.values()if v is not None])
    print('Missing',*[m for m,x in records.items()if x is None])
    if records['0'] is None:return
    found=[m for m in modes[1:]if records[m] is not None]
    rows=[z for m in found for lo,hi in windows for z in analyze(m,records[m][0],records['0'][0],lo,hi)]
    spreads=[z for m in found for lo,hi in windows for z in spread(rows,lo,hi,m)]
    write('results.csv',rows);write('spreads.csv',spreads)
    print('k lo tracker v ratio vOnly_fixed fixed sqrt fourth linear exp reciprocal linearErr')
    for z in rows:
        if z['tracker']=='K55' or (z['k']=='.48' and z['lo']==40):
            print(z['k'],z['lo'],z['tracker'],*(f"{z[k]:.9f}" for k in 'v ratio vOnly_fixed fixed sqrt fourth linear exp reciprocal linearErr'.split()))
    print('k lo group speed vOnlySpan matchedSpan remaining halved')
    for z in spreads:
        if z['law']=='fixed':
            print(z['k'],z['lo'],z['group'],*(f"{z[k]:.8f}"for k in ['vSpan','vOnlySpan','matchedSpan','remaining']),z['halved'])
    if rows:
        print('All valid',all(z['valid'] and z['restValid'] for z in rows))
if __name__=='__main__':main()
