import sys,numpy as np
sys.path.insert(0,'../../round1067/inequality')
from cone import Wave,record
from pathlib import Path
from scipy.optimize import linprog
from functools import lru_cache
c=.712768189823743
@lru_cache(None)
def wave(n):return Wave(947 if n==1073 else n,.008)
def cases():
    for n,folder in [(1066,'sharp'),(947,'reunion'),(1062,'bound'),(1073,'direct')]:
        w=wave(n)
        for q in 'lmp':
            stem=f'../../round{n}/{folder}/high_{q}200_.04_960_2'
            if not Path(stem+'.npy').exists():continue
            z=np.load(stem+'.npy')
            isolated='863/third' if q=='p' else '860/memory'
            r=np.load(f'../../round{isolated}/isolated_{q}200_.04_1080_2.npy')[:,1]
            d=np.loadtxt(stem+'.txt').reshape(961,2,3,10)[:,0,1]
            if n==1073:
                x,p,raw=np.load('../../round1073/direct/paths.npz')[q+'960']/c
                assert max(abs(raw-d[:,3]/c))<1e-6
                assert np.max(abs(z[:,:2]-np.load(f'../../round947/reunion/high_{q}200_.04_960_2.npy')))<1e-6
                report=[(2,'smooth',x),(3,'past',p)]
            else:report=[(1,'original',d[:,3]/c)]
            for j,name,x in report:
                y,H,_=record(r,z[:,j],np.zeros(len(z)),np.arange(len(z)))
                assert np.min(np.diff(y+.046*H[:,2]))>0
                yield f'{n} {q} {name}',w,x,np.c_[y-w.times,H[:,2]]*1e6
def stats(label,w,x,u):
    t=w.times
    D=1e6*(np.mean(w.W(450))-450)
    X=660+w.d/2
    I=np.arange(880,961)
    y=u@np.array([[1,1],[0,.046]])
    mx=np.max(np.abs(np.diff(x)))
    assert mx<1 and np.min(y[I])>-40000
    assert np.min(t[I]-(1+w.e)*np.sqrt(t[I]**2-(t[I]-X)**2))>.04
    # X here is the right endpoint of F's support.
    # Maximal gains for paths hitting the recorded axial positions every sample.
    a,b=w.W(t,x)
    du,dv=np.diff(a),np.diff(b)
    assert min(du.min(),dv.min())>0
    rate=1e6*(np.sqrt(du*dv)-1)
    N=np.r_[0.,rate.cumsum()]
    d=y-N[:,None]
    f=y[450]-D
    g=y[I]-y[450]-D
    Q=np.r_[u[450:451],u[I]-u[450]]-[D,0]
    # The best excess over all coefficients, restricted to c with guaranteed clearance.
    # |c|<=1 is safe for all cases printed below.
    assert np.min(u[I,0]-abs(u[I,1]))>-40000
    lp=linprog([0,1],A_ub=np.c_[Q[:,1],-np.ones(len(Q))],b_ub=-Q[:,0],bounds=[(-1,1),(None,None)])
    assert lp.success
    P=np.r_[Q[0:1],Q[1:]/2]
    rp=linprog([0,1],A_ub=np.c_[P[:,1],-np.ones(len(P))],b_ub=-P[:,0],bounds=[(-1,1),(None,None)])
    # Sharp L∞ projection of a sequence onto nonincreasing gains after clearance,
    # with ceiling for both halves and origin fixed.
    a0=y[450]
    late=y[I]
    rise=(late-np.minimum.accumulate(late,axis=0)).max(0)
    dist=np.maximum.reduce([f,(g.max(0))/2,(late-2*D).max(0),rise/2,np.zeros(2)])
    # Max observed rise in cumulative discrepancy over any sampled-position segment
    r=d-np.minimum.accumulate(d,axis=0)
    i=np.argmax(r[:,1]);j=np.argmin(d[:i+1,1])
    print(label,'D',round(D,4),'xpeak vstep peak',round(max(abs(x)),4),round(mx,6))
    print('first secondMean peak t sumMean raw, then .046',np.column_stack([f,g.mean(0),g.max(0),I[g.argmax(0)],g.mean(0)+f]).round(4))
    print('postrise, minimax distance fixed, free c coefficient & excess, free c distance lower',rise.round(3),dist.round(3),lp.x.round(5),rp.x.round(5))
    print('path penalty 1st, 2nd mean, worst seg, required sup change any sampled path',np.round([D-N[450],D-np.mean(N[I]-N[450]),j,i,r[i,1],max(r[i,1]/2,np.max(d[:,1]))],4))
    return D,y,g,dist
if __name__=='__main__':
    np.set_printoptions(suppress=True,linewidth=180)
    for case in cases():stats(*case)
