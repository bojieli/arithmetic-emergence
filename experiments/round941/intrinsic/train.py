from intrinsic import *
@lru_cache(None)
def train_data(q):
    with np.load(f'../../round858/memory/fold_{V.tags[q]}_1.0_0.0625_4320_10000_145.npz')as f:return f['A'],f['Y']
def tangent(q,ids,clock='ellipse'):
    A,Y=train_data(q);A=A[ids];Y=Y[ids]
    W=train_data('l')[0][ids]
    C=coord(W) if clock=='ellipse' else phase(W,'project')
    p=phase(A,'project')
    eps=.001
    dphase=(phase(A+eps*Y,'project')-phase(A-eps*Y,'project'))/(2*eps)
    dy=(V.features(A+eps*Y)-V.features(A-eps*Y))/(2*eps)
    F=V.features(A)[:,1:]
    dX=CubicSpline(p,np.column_stack((C,F)),axis=0)(p,1)*dphase[:,None]
    return C,np.column_stack((dX[:,0],dy[:,1:]-dX[:,1:]))
def fit(C,X,width=10):
    Z=[]
    for lo in np.arange(32,250.1,.5)*2*np.pi:
        i,j=np.searchsorted(C,[lo,lo+width*2*np.pi])
        Z.append(obs(C[i:j],X[i:j]))
    Z=np.array(Z);D=Z[:,1:];y=Z[:,0]
    norm=np.mean(D*D,0)**.5
    beta=np.linalg.lstsq(D/norm,y,rcond=.001)[0]/norm
    return beta,np.mean((D@beta-y)**2)**.5/np.mean(y*y)**.5
@lru_cache(None)
def coeff(q):return fit(*tangent(q,np.arange(len(train_data(q)[0]))))[0]
def tables(ids,clock='ellipse'):
    a=iso('l')[ids];C=coord(a) if clock=='ellipse' else phase(a,'project')
    return {q:(phase(iso(q)[ids],'project'),np.column_stack([C,V.features(iso(q)[ids])[:,1:]]))for q in 'lmp'}
def training():
    for w in [10,5,15]:
        pars={}
        for q in 'lmp':
            a,b=fit(*tangent(q,np.arange(4321)),w)
            print(w,q,'coef',a,'error',b);pars[q]=a
        print('R936 fixed',score(measure(np.arange(1081)),lambda q:pars[q],detail=w==10))
        print('R936 moving',score(measure(np.arange(1081),k=1),lambda q:pars[q]))
    rng=np.random.default_rng(941)
    for cap in [2,3]:
        for typ in ['irreg','drop']:
            ids=np.unique(np.minimum(np.r_[0,np.cumsum(rng.integers(1,cap+1,4320))],4320)) if typ=='irreg' else np.flatnonzero(rng.random(4321)>.1)
            ids=np.unique(np.r_[0,ids,4320])
            if max(np.diff(ids))>6:continue
            pars={q:fit(*tangent(q,ids))[0]for q in 'lmp'}
            print(typ,cap,len(ids),score(measure(np.arange(1081)),lambda q:pars[q]))
if __name__=='__main__':training()
