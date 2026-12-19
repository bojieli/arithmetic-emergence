"""All inputs are raw real vectors in observation order."""
import numpy as np

def center(x):
    return x-x.mean(axis=-1,keepdims=True)
def angle(a,b):
    product=np.linalg.norm(a,axis=-1)*np.linalg.norm(b,axis=-1)
    assert np.all(product>0)
    return np.arccos(np.clip(np.sum(a*b,axis=-1)/product,-1,1))
def sphere(x):
    a=center(x)
    return np.r_[0.,np.cumsum(angle(a[:-1],a[1:]))]
def multiple(x,valid):
    # Batch of independent trailing windows, left padded with zeros.
    a=center(x)
    raw=angle(x[:,-2],x[:,-1])
    primary=angle(a[:,-2],a[:,-1])
    # Learn top two directions from 8 by 8 Gram matrices. Project the two
    # newest measurements using the same plane, avoiding basis sign choices.
    G=a@a.transpose(0,2,1)
    n=valid.sum(1)
    d,U=np.linalg.eigh(G)
    z=U[:,-2:,-2:]*np.sqrt(d[:,None,-2:])
    plane=angle(z[:,0],z[:,1])
    R=np.eye(x.shape[1])-valid[:,:,None]*valid[:,None,:]/n[:,None,None]
    d,U=np.linalg.eigh(R@G@R)
    z=(G[:,-2:]@R@U[:,:,-2:])/np.sqrt(np.maximum(d[:,None,-2:],1e-30))
    aff=plane.copy()
    ok=n>2
    aff[ok]=angle(z[ok,0],z[ok,1])
    # Direction of successive chords; phase registered at second snapshot.
    delta=a[:,-2:]-a[:,-3:-1]
    der=np.zeros(len(n))
    der[ok]=angle(delta[ok,0],delta[ok,1])
    return np.column_stack([primary,plane,aff,raw,der])
def ticks(x):
    idx=np.arange(1,len(x))[:,None]+np.arange(-7,1)
    valid=idx>=0
    vals=multiple(np.where(valid[:,:,None],x[idx.clip(min=0)],0.),valid)
    return np.vstack([np.zeros(5),np.cumsum(vals,axis=0)])
