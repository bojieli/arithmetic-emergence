"""Post-score attribution only. Same ridge choices, omit target training."""
from train1029 import *
from pathlib import Path
options=[('carrier','raw',9),('carrier','relative',9),('carrier','bound',9),
         ('carrier_only','raw',9),('carrier_only','bound',9),('carrier_only','bound',1),
         ('scalar','raw',9),('norms','raw',9),('all','raw',9),('all','raw',9,.01),('all','physical',9,.01)]
def diagnostic(omit):
    src=[q for q in 'lmp' if q!=omit]
    data=[profile_data(q) for q in src]
    out=[]
    for s,f,d,*fixed in options:
        choice=s,f,'none',d
        def est(k,lam):
            A=[transform(q,m[g!=k].mean(0),choice) for q,(g,m)in zip(src,data)]
            return fit(np.mean(A,0),lam)
        def score(lam):
            return sum(loss(m[g==k].sum(0),coefficient(q,est(k,lam),choice))
                       for k in range(4) for q,(g,m)in zip(src,data))
        lam=min(fixed or lams[:4],key=score)
        out.append(coefficient(omit,est(-1,lam),choice))
        print(omit,s,f,d,lam)
    assert np.allclose(out[2],np.load('coeff_'+omit+'.npy')[2])
    return np.stack(out)
def dense(q,r,co):
    if r==1008:
        d=np.load('../../round1008/joint/loaded_'+q+'_0.0625.npz')
    else:
        d=np.load('../../round'+str(r)+('/rate/'if r==1027 else '/asymmetric/')+q+'.npz')
    a=rest(q)
    if r!=1008:a=np.vstack([a,np.load('../../round1028/asymmetric/extra_'+q+'.npy')])
    t=np.arange(2185)
    u=lambda t0,w:np.sin(np.pi*np.clip((t-t0)/w,0,1))**6
    b=E*(np.load('../../round1008/joint/drive.npz')['b'][t] if r==1008 else u(240,560) if r==1027 else u(240,760)-1.25*u(580,280))
    for sign in [1,-1]:
        x=d[str(float(sign))if r==1008 else str(sign)]
        y,H,e=record(a,x,b*sign,t)
        shift=1.e6*(e[:,None]-H[:,:54]@co.T)
        yield np.mean(shift**2,0),abs(shift[2096:2177].mean(0))
if __name__=='__main__':
    co={q:diagnostic(q) for q in 'lmp'}
    for r in [1028,1027,1008]:
        X=np.array([a for q in ('lp'if r==1008 else 'lmp')for a in dense(q,r,co[q])])
        print(r,'rms late')
        for o,(rms,late)in zip(options,np.column_stack([np.sqrt(X[:,0].mean(0)),X[:,1].mean(0)])):
            print(o,round(rms,3),round(late,3))
