from pathlib import Path
import sys,os
import numpy as np
from scipy.optimize import linprog
os.chdir('../../round1013/filter')
sys.path.insert(0,str(Path.cwd()))
from score import rec,proj,CubicSpline
N=301
A=np.array([np.ones(N),(np.arange(N)-150)/150])
B=np.column_stack([A,-A])
d=np.array([1.,0])
def rows(f,q,k):
    a,p,m=rec(f,q,k,.0625)
    inv=CubicSpline(proj(a),np.arange(len(a)))
    y=np.stack([inv(proj(u))-np.arange(len(a)) for u in (p,m)])*1e6
    return np.array([y[:,2096-j:2177-j].mean(1) for j in range(N)]).T
def minimum(z,tol):
    m=np.column_stack([z,-z])
    r=linprog(np.ones(2*N),A_ub=np.vstack([m,-m]),b_ub=np.full(2*len(z),float(tol)),A_eq=B,b_eq=d,method='highs')
    assert r.success
    w=r.x[:N]-r.x[N:]
    assert np.max(abs(z@w))<tol+1e-4 and np.max(abs(A@w-d))<1e-6
    assert abs(r.fun-(d@r.eqlin.marginals+tol*r.ineqlin.marginals.sum()))<1e-5
    return r.fun
for q in 'lmp':
    z=[]
    for family in ([999] if q=='m' else [999,1008]):
        for hold in ['loaded','stripped']:
            a=rows(family,q,hold)
            z.extend(a)
            y=a.mean(0)
            lo,hi=min(y),max(y)
            simple=1+2*max(0,lo-100)/(hi-lo)
            print(q,family,hold,'range, simple bound, exact even, both',np.round([lo,hi,simple,minimum(y[None],100),minimum(a,100)],4))
    print(q,'common per species',[(tol,round(minimum(np.array(z),tol),3))for tol in [500,250,100]])
    # Any vector y supplies a Cauchy bound on the norm of the original 301 taps.
    Z=np.vstack([A,z])
    b=np.r_[d,np.zeros(len(z))]
    # Project constraints to their row span, then minimize squared norm by enumerating active interval faces.
    import itertools
    best=float('inf')
    for pattern in itertools.product((-1,0,1),repeat=len(z)):
        ix=np.flatnonzero(pattern)
        mat=Z[np.r_[0,1,ix+2]]
        rhs=np.r_[d,np.array(pattern)[ix]*100.]
        w=np.linalg.lstsq(mat,rhs,rcond=None)[0]
        if np.linalg.norm(w)>=best or np.max(abs(np.array(z)@w))>100.00001:continue
        if max(abs(mat@w-rhs))>1e-5:continue
        best=np.linalg.norm(w)
        y=np.zeros(len(Z))
        y[np.r_[0,1,ix+2]]=np.linalg.lstsq(mat.T,w,rcond=None)[0]
        dual=(y@b-100*abs(y[2:]).sum())/np.linalg.norm(Z.T@y)
    print(q,'min white noise gain, lower bound',best,dual)
    assert abs(best-dual)<1.e-5
