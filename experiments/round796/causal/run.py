from pathlib import Path
import sys,csv
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.signal import butter,sosfiltfilt,hilbert
sys.path.insert(0,'../../round793/phase')
from init import data,c
from functools import lru_cache
ids,_=data('tour')
assert np.array_equal(ids,data('balanced')[0])
mass=(4*np.eye(125)-np.eye(125)[ids[:,1:]].sum(1))/8
eig,V=np.linalg.eigh(mass)
V=V[:,abs(eig-.1727457514)<1e-8]
assert V.shape==(125,14)

def endpoint(y):
    """Past and present samples only. Return analytic-vector endpoint and diagnostics."""
    n=len(y)
    y=y-y.mean(axis=0)
    power=(y*y).sum()
    if power<1e-25:raise ValueError('constant')
    grid=8*n
    p=np.sum(abs(np.fft.rfft(y,n=grid,axis=0))**2,axis=1)
    peak=p.argmax()
    if peak in (0,grid//2):raise ValueError('DC or Nyquist')
    t=np.arange(1-n,1)
    def fit(w,score=True):
        A=np.column_stack([np.cos(t*w),np.sin(t*w)])
        A-=A.mean(axis=0)
        B=np.linalg.lstsq(A,y,rcond=None)[0]
        err=np.sum((y-A@B)**2)/power
        if score:return err
        return B[0]-1j*B[1],1-err,w
    lo,hi=2*np.pi*np.array([max(.1,peak-6),min(grid/2-.1,peak+6)])/grid
    opt=minimize_scalar(fit,bounds=(lo,hi),method='bounded',options={'xatol':1e-10})
    return fit(opt.x,False)
def run(z,n):
    phase=np.full(len(z),np.nan)
    diagnostics=[]
    prev=None
    for j in range(n-1,len(z)):
        a,fit,w=endpoint(z[j+1-n:j+1])
        if prev is None:
            phase[j]=0.
            overlap=1.
        else:
            h=np.vdot(prev,a)
            overlap=abs(h)/(np.linalg.norm(prev)*np.linalg.norm(a))
            phase[j]=phase[j-1]+np.angle(h)
        prev=a
        diagnostics.append([fit,overlap,w])
    return phase,np.array(diagnostics)
def phase(y):
    return np.r_[0,np.cumsum(np.angle((y[1:]*y[:-1].conj()).sum(axis=1)))]
def checks():
    t=np.arange(100)
    for sig in [np.ones((100,2)),np.column_stack([(-1.)**t,(-1.)**t])]:
        try:run(sig,24)
        except ValueError as e:print('rejected',e)
        else:raise AssertionError()
    for sign in [1,-1]:
        y=np.column_stack([np.cos(.68*t),np.sin(sign*.68*t)])
        ph,_=run(y,24)
        print('circular',sign,'max absolute drift',np.max(abs(ph[23:]-.68*(t[23:]-23))))
        assert np.nanmax(abs(ph-.68*(t-23)))<1e-6

@lru_cache(None)
def traces(f):
    y=np.loadtxt(f)
    assert y.shape==(241,127) and np.array_equal(y[:,0],np.arange(241))
    z=y[:,2:]@V
    q=y[:,2:].reshape(-1,25,5)@(np.exp(4j*np.pi*np.arange(5)/5)/5)
    b=butter(4,np.array([.23,.55])/np.pi,btype='bandpass',output='sos')
    a=np.pad(z,((96,96),(0,0)),mode='reflect')
    ref=phase(hilbert(sosfiltfilt(b,a,axis=0),axis=0)[96:-96])
    return z,y[:,1],ref,phase(q)

@lru_cache(None)
def read(f,n):
    z,x,ref,raw=traces(f)
    ph,d=run(z,n)
    if n==24:
        test,_=run((np.loadtxt(f,max_rows=101)[:,2:]@V),n)
        assert np.allclose(test,ph[:101],equal_nan=True,atol=1e-10,rtol=0)
    steps=np.diff(ph[n-1:])
    valid=(d[:,0].min()>=.8 and d[:,1].min()>=.8 and steps.min()>0 and steps.max()<np.pi)
    diag=dict(fit=d[:,0].min(),overlap=d[:,1].min(),minstep=steps.min(),maxstep=steps.max(),valid=int(valid))
    return ph-ph[40],x,ref-ref[40],raw-raw[40],diag
def pairs():
    for law in ['tour','balanced']:
        def f(mode):
            src='792/mixing' if mode in ('rest','boost') else '795/speeds'
            return f'../../round{src}/{law}_{mode}_.04_1_240.txt'
        for mode in ['boost','.15','.30','.42']:
            yield law+'04'+mode,f(mode),f('rest'),.739785923 if law=='tour' else c
    for tag in ['weak','mixed','pure']:
        def f(mode):return f'../../round793/phase/{tag}/tour_{mode}_.02_1_240.txt'
        yield tag+'02',f('boost'),f('rest'),.73955878
def score(tag,moving,rest,u,n):
    p,x,h,q,diag=read(moving,n)
    r,_,rh,_,rd=read(rest,n)
    assert np.all(np.diff(r[40:])>0)
    t=np.arange(201)
    age=np.array([np.interp(p[40+i],r[40:41+i],t[:i+1],left=np.nan,right=np.nan) for i in t])
    for end in [200,240]:
        s=slice(40,end+1)
        j=t[:end-39]
        a=age[:end-39]
        l=j-j.mean()
        slope=lambda y:l@y[s]/(l@l)
        v=slope(x)
        target=np.sqrt(1-(v/u)**2)
        ratio=slope(p)/slope(r)
        err=a-target*j
        phase_err=p[s]-h[s]
        mx=lambda z:np.max(abs(z))
        drift=mx(phase_err)
        row=dict(tag=tag,n=n,end=end,v=v,target=target,ratio=ratio,rateErr=ratio-target,
            commonErr=ratio-np.sqrt(1-(v/c)**2),hilbert=slope(h)/slope(rh),phaseMax=drift,phaseEnd=phase_err[-1],
            restMax=mx(r[s]-rh[s]),rawMax=mx(q[s]-h[s]),ageMax=mx(err),ageEnd=err[-1],
            missing=np.isnan(a).sum(),**diag)
        row['passed']=int(diag['valid'] and rd['valid'] and drift<=.25 and row['restMax']<=.25 and abs(ratio-target)<=.003 and mx(err)<1)
        yield row
if __name__=='__main__':
    checks()
    rows=[row for n in [24,16,32] for pair in pairs() for row in score(*pair,n)]
    with open('scores.csv','w') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
    for f in sorted(set(f for _,a,b,_ in pairs() for f in (a,b))):
        p,x,h,q,d=read(f,24)
        print(f,*(f'{k}={v:.5f}' for k,v in d.items()))
    cols='v ratio target rateErr commonErr hilbert phaseMax phaseEnd restMax rawMax ageMax ageEnd missing passed'.split()
    for n in [24,16,32]:
        for end in [200,240]:
            print(n,end,*cols)
            for row in rows:
                if row['n']==n and row['end']==end:print(row['tag'],*(f'{row[k]:.6f}' for k in cols))
