import numpy as np,sys

from functools import lru_cache
sys.path.insert(0,'../../round600/abelian')
from bands import *
def levels(nw):
    a,b,c=spectrum(np.sqrt)
    base=np.array(a+b[1:]+c[1:])
    E=np.sort(np.r_[base,*[base+d for d in a[1:3]]] if nw==5 else base)
    return E[np.r_[True,np.diff(E)>1.e-10]]
def design(e,t,robust=False):
    omega=np.sqrt(e);z=t[:,None]*omega
    H=np.column_stack([np.ones(len(t)),t[:,None]*np.sinc(z/np.pi)])
    if robust:H=np.column_stack([H,(t[:,None]*np.cos(z[:,1:])-H[:,2:])/omega[1:]])
    return H
@lru_cache(None)
def weights(nw,T=160,step=2,robust=False):
    e=levels(nw)
    t=np.arange(0,T+1,step)
    H=design(e,t,robust)
    w=np.linalg.pinv(H,rcond=1.e-13)[1:4]
    return t,w
def error(W,N,j,rank,eps):
    # maximum perturbation using |K/rank| <= 1
    ramp=W[0]
    eta=eps*N*np.sum(abs(ramp))
    if eta>=1:return np.inf
    gain=max(np.sum(abs(W[j]/rank+s*ramp)) for s in (-1,1))
    return eps*N*gain/(1-eta)
def retrieve(Y,W,ranks):
    coeff=W@Y
    return coeff[1:]/coeff[0]/ranks[:,None]
def ranks(nw):return np.array([10,16 if nw==5 else 14])
def sortederr(X,Y):return abs(np.sort(X)-np.sort(Y)).max(axis=1)
def carry(M,nw,j):
    V,_=graph(nw);x=V[:,0]
    z=V[:,j];same=np.delete(V,j,axis=1)
    mask=np.all(same[:,None]==same,axis=-1)
    U=sum(np.cos(2*np.pi*k*(z[:,None]-z+x[:,None]/5)/5) for k in range(-2,3))*mask/5
    return U@M@U.T
def bounds():
 for nw in (1,5):
    e=levels(nw);N=nw*125
    print('N',N,'levels',len(e),'ranks',ranks(nw))
    for T,step,robust in [(48,2,False),(64,2,False),(80,2,False),(96,2,False),(120,2,False),(160,2,False),(160,1,False),(160,2,True),(240,2,True),(320,2,True)]:
        t,W=weights(nw,T,step,robust)
        H=design(e,t,robust)
        leak=abs(W@H-np.eye(H.shape[1])[1:4]).max()
        ll=np.sum(abs(W),axis=1)
        print(T,step,int(robust),len(t),'leak %.3g'%leak,'L1',ll,'1e-7 bounds',*[error(W,N,j,r,1.e-7) for j,r in enumerate(ranks(nw),1)])
if __name__=='__main__':bounds()
