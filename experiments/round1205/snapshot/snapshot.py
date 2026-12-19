"""Recover R1204 active graph using one delayed frame for each of 16 resets."""
import csv, sys, contextlib, io
from pathlib import Path
import numpy as np
sys.path.insert(0,'../../round1204/probe')
from probe import G,M,V,t,b,weights,powers,infer,n
# Import the exact R1204 launch routine without its expensive top-level sweep.
src=Path('../../round1204/probe/active.py').read_text().split('from local import')[0]
exec(compile(src,'active:clock','exec'))
delays=[.001,.002,.005,.01,.0125,.015,.02,.025,.03,.04]
noise=[0,1e-11,1e-10,3e-10,1e-9,2e-9,3e-9,1e-8,3e-8,1e-7]
rng=np.random.default_rng(1205)
perms=[rng.permutation(n) for _ in range(8)]
jitter=rng.uniform(-1,1,(8,20,4,4,n))
assert np.allclose([weights@(t**k) for k in range(4)],[0,0,0,1])
F=33.
rev=G[[1,3]]
def rhs(s):
    x,w,z,p=s
    g=(np.roll(x,-1,axis=2)-x)*2
    D=lambda v:(v[...,G[[0,2]]]-v[...,None,:])/np.sqrt(8)
    adj=lambda v:(v[...,0,rev[0]]+v[...,1,rev[1]]-v.sum(-2))/np.sqrt(8)
    Y=z+.5*D(g*g)
    stress=g*(.95+adj(Y))
    return w,2*(stress-np.roll(stress,1,axis=2))-.5*x*adj(D(x*x)),1.6*p,-1.6*Y

def step(s,dt):
    def shift(a,d):return tuple(x+d*y for x,y in zip(s,a))
    a=rhs(s);c=rhs(shift(a,dt/2));e=rhs(shift(c,dt/2));f=rhs(shift(e,dt))
    return tuple(x+dt/6*(i+2*j+2*k+l) for x,i,j,k,l in zip(s,a,c,e,f))

def measure(state,perm,d,amp=1,count=8,offset=0):
    X,v,z,p=state
    xx=np.broadcast_to(X,(4,4,len(X),n)).copy()
    mid=len(X)//2
    xx[:,:,mid]+=(amp*t[:,None,None]*b+offset)[:,:,np.argsort(perm)]
    s=xx,np.broadcast_to(v,xx.shape),z,p
    for _ in range(count):s=step(s,d/count)
    return s[0][:,:,mid,:][:,:,perm]

def score(X,d,perm,amp=1,calib=0.):
    # calib is the fractional increase in actual delay relative to assumed delay.
    y=X*(2*(1+calib)**2/(F*d*d*amp**3))
    result,valid,_=infer(y)
    truth=4*np.eye(n)-8*M[np.ix_(perm,perm)]
    raw=np.einsum('i,ijk->jk',weights,y)*16*127/b+4*powers
    bias=raw-powers@truth
    exact=np.array_equal(result,truth)
    assert (not exact or valid) and (abs(bias).max()>=.5 or exact)
    return int(exact),int(valid and not exact),abs(bias).max(),float(np.min((.5-abs(bias))*b))*F*(d/(1+calib))**2*amp**3/(2032*512)
def run(args):
    moving,index=args
    perm=perms[index]
    with contextlib.redirect_stdout(io.StringIO()):state=clock(8,moving)
    rows=[]
    for d in delays:
        x=measure(state,perm,d)
        for eta in noise:
            obs=[score(x+eta*u,d,perm) for u in jitter[index,:(20 if eta else 1)]]
            ok,fp,err,bound=np.array(obs).T
            rows.append((moving,index,d,eta,len(ok),int(sum(ok)),int(sum(fp)),max(err),min(bound) if not eta else 0.))
    return rows

def control():
    p=perms[0]
    with contextlib.redirect_stdout(io.StringIO()):
        old=clock(8,1);fine=clock(16,1)
    for d in (.005,.01,.015,.02):
        for label,state,amp,count in [('base',old,1,8),('history',fine,1,8),('steps',old,1,16),('half',old,.5,8),('quarter',old,.25,8)]:
            y=measure(state,p,d,amp,count)
            ok,fp,err,bd=score(y,d,p,amp)
            success=sum(score(y+1e-9*u,d,p,amp)[0] for u in jitter[0])
            print('control',d,label,ok,fp,'max',round(err,9),'at 1e-9',success)
            if label=='base' and d==.01:
                for cal in [-.002,-.001,-.0005,0,.0005,.001,.002]:
                    print('delay bias',cal,score(y,d,p,calib=cal)[:3])
    for err in [1e-10,1e-9,3e-9,1e-8,1e-7]:
        y=measure(old,p,.01,offset=err*jitter[0,0])
        print('offset',err,score(y,.01,p)[:3])
    # Exact worst-case additive noise radius for one deterministic arm.
    x=measure(old,p,.01)
    _,_,_,bd=score(x,.01,p)
    for scale in (.98,1.02):
        for sign in (-1,1):
            y=x+np.sign(weights[:,None,None])*bd*scale*sign
            print('adversary',bd,scale,sign,score(y,.01,p)[:3])
def summary():
    data=np.genfromtxt('answers.csv',delimiter=',',names=True)
    print('noise order',noise)
    for m in [0,1]:
        for d in delays:
            rows=data[(data['moving']==m)&(data['delay']==d)]
            ok=[int(sum(rows['ok'][rows['noise']==eta])) for eta in noise]
            z=rows[rows['noise']==0]
            print(m,d,*ok,'peak bias %.7g'%max(z['error']),'guarantee %.4g'%max(0,min(z['radius'])))
    print('total decodes',int(sum(data['trials'])),'false positives',int(sum(data['fp'])))
if __name__=='__main__':
    from multiprocessing import get_context
    with get_context('spawn').Pool(3) as pool:
        with open('answers.csv','w') as f:
            a=csv.writer(f,lineterminator='\n')
            a.writerow(['moving','perm','delay','noise','trials','ok','fp','error','radius'])
            for block in pool.imap(run,[(m,i) for i in range(8) for m in (1,0)]):
                a.writerows(block);f.flush()
    summary()
    control()
