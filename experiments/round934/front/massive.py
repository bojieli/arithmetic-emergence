from common import *
from scipy.linalg import eigh
from scipy.sparse import csc_matrix
def calc(tag,k):
    # solve invariant subspace by simultaneous minimization in current/previous correction space
    A,group,pre,m=matrices(tag,k)
    n=m//N
    Y=np.tile(U[:,:25],(n,1)).astype(complex)/np.sqrt(n)
    W0=V@H@V.T
    P0=np.zeros_like(Y);R0=np.zeros_like(Y)
    oldu=None;olda=None
    for it in range(75):
        Y=np.asfortranarray(Y)
        AY=np.column_stack([A(x)for x in Y.T])
        val,J=eigh(Y.conj().T@AY)
        Y=Y@J;AY=AY@J
        R=AY-Y*val
        err=np.linalg.norm(R,axis=0)
        if max(err)<1e-7:break
        d=np.column_stack([pre(x)for x in R.T])
        if oldu is not None:
            d-=oldu@(oldu.conj().T@d)
        d-=Y@(Y.conj().T@d)
        d=np.linalg.qr(d)[0]
        ad=np.column_stack([A(x)for x in d.T])
        R=np.column_stack([d,oldu]) if oldu is not None else d
        AR=np.column_stack([ad,olda]) if oldu is not None else ad
        K=Y.conj().T@AR
        Tm=np.block([[np.diag(val),K],[K.conj().T,R.conj().T@AR]])
        S0,J=eigh(Tm,subset_by_index=[0,24])
        delta=R@J[25:]
        Y=Y@J[:25]+delta
        Y=np.linalg.qr(Y)[0]
        delta-=Y@(Y.conj().T@delta)
        oldu=np.linalg.qr(delta)[0]
        olda=np.column_stack([A(x)for x in oldu.T])
    assert max(err)<1e-6
    S=Y.reshape(n,N,-1).sum(0)/np.sqrt(n)
    w=np.sum((S.conj()*(W0@S)).real,axis=0)
    sec=np.argsort(np.linalg.norm(V.T@S,axis=0))[-14:]
    idxs=np.sort(sec)
    om=np.sqrt(val[idxs]);gg=np.array([group(v)for v in Y[:,idxs].T])/om
    weights=w[idxs]
    r=weights.sum();weights/=r
    c0={'tour':.71362535597,'pal':.71287818,'cube':.8345015}[tag]
    freq=np.sqrt(mu+c0*c0*k*k)
    v=c0*c0*k/freq
    print(tag,k,'iterations maxerr meanWweight',it,max(err),r,'speeds',np.sqrt((val[idxs]-mu)/k**2)[[0,-1]],'om vg errors',weights@om-freq,weights@gg-v,'vg min mean max',gg.min(),weights@gg,gg.max(),'coherence',abs(weights@np.exp(1j*160*om))**2,flush=True)
if __name__=='__main__':
 for tag in ['tour','pal','cube']:
    for k in [.48,.1,.25,.4]:
        calc(tag,k)
