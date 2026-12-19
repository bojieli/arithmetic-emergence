from pathlib import Path
import sys,csv
sys.path.insert(0,'../../round541/calibration')
from helpers import *
def generate(seq,i,sigma,span=.25,skew=.003):
    rng=np.random.default_rng(54800+i)
    t=np.arange(81)*.05
    off=rng.uniform(-span,span,20)
    drift=rng.normal(0,skew,20)
    signs=rng.choice([-1,1],20)
    times=.5+t[:,None]*(1+drift)+off
    x=interpolate(seq,times)[0]
    y=x+rng.normal(size=x.shape)*sigma
    return reorder(y,signs),signs*signs[0],np.stack([signs[0]*(off-off[0]+2*(drift-drift[0]))/(1+drift),drift/(1+drift)])
def reorder(y,s):return np.where(np.array(s)[None,:,None]==1,y,y[::-1])
def mat(y,gain=1.,delta=0):
    # exact reflection decomposition at grid samples. Simpson quadrature
    high=y[42:69].reshape(27,-1);low=y[38:11:-1].reshape(27,-1)
    z=np.arange(-13,14)/13
    quad=np.array([1,4]+[2,4]*12+[1])/39
    wt=quad*(1-z*z)**4
    dd=quad*(-8*(1-z*z)**3+48*z*z*(1-z*z)**2)/h**2
    ids=np.arange(delta,12500,5)
    ei=(high[:,ids]+low[:,ids])*.5;oi=(high[:,ids]-low[:,ids])*.5
    out=np.zeros((len(ids),20));rows=np.arange(len(ids))
    own=dd@oi+.375*(wt@(oi*(3*ei**2+oi**2)))
    for k in range(48):
        js=D[ids,k]
        ej=(high[:,js]+low[:,js])*.5;oj=(high[:,js]-low[:,js])*.5
        if k<42:
            own-=.5*b[k]*(wt@(oi*(ej**2+oj**2)))
            out[rows,js//625]-=b[k]*(wt@(ei*ej*oj))
        else:
            own+=gain*g[k-42]*(wt@oi)
            out[rows,js//625]-=gain*g[k-42]*(wt@oj)
    out[rows,ids//625]+=own
    return out
def spectral(y,gain=1.):
    A=mat(y,gain)
    s,v=np.linalg.svd(A,full_matrices=False)[1:]
    signs=np.where(v[-1]*v[-1,0]>=0,1,-1)
    return signs,s[-2]/max(s[-1],1e-20),min(abs(v[-1]))
def baseline(y):
    odd=(y[55]-y[25])
    return np.r_[1,np.cumprod(np.where((odd[:-1]*odd[1:]).sum(1)>0,1,-1))]
def estimate(y,sig):
    s=CubicSpline(np.arange(81)*.05,reorder(y,sig))
    o=np.zeros((2,20));factor=1.
    for i in range(9):
        R,J=eq(s,o,factor)
        step,_,rank,q=np.linalg.lstsq(J,-R,rcond=1e-10)
        o[0,1:]+=step[:19];o[1]+=step[19:39];factor+=step[39]
        if max(abs(step))<1e-9:break
    test=eq(s,o,factor,delta=3)[0]
    return o,factor,rank,np.mean(test**2)**.5
if __name__=='__main__':
    with open('trials.csv','w') as f:
        w=csv.writer(f);w.writerow('kind gain sigma i misses baseline gap minv offset95 rate95 fit rank rms'.split())
        for kind in ['mixed','wave']:
            for gain in [1.,.64]:
                seq=trajectory(kind,.00625,gain)
                for sigma in [0,1e-5]:
                    for i in range(4):
                        y,true,target=generate(seq,i,sigma)
                        sig,gap,small=spectral(y)
                        try:
                            est,fac,rank,rms=estimate(y,sig)
                            eo=np.percentile(abs(est[0,1:]-target[0,1:]),95)
                            er=np.percentile(abs(est[1]-target[1]),95)
                        except ValueError:eo=er=fac=rank=rms=np.nan
                        row=[kind,gain,sigma,i,np.sum(sig!=true),np.sum(baseline(y)!=true),gap,small,eo,er,fac,rank,rms]
                        w.writerow(row);print(*row,flush=True)
                del seq
