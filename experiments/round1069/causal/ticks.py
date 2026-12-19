"""Causal local clock. No exposure index, timestamp or schedule argument."""
import numpy as np
carrier=np.exp(4j*np.pi*np.arange(5)/5)/5
def state(row):
    v=row.reshape(25,5)@carrier
    return v,np.linalg.norm(v)/(1+row.mean())
def build_table(isolated):
    v=isolated.reshape(-1,25,5)@carrier
    ph=np.unwrap(np.angle(v@v[0].conj()))
    p=np.linalg.norm(v,axis=1)/(1+isolated.mean(1))
    assert np.diff(ph).min()>0
    return ph,np.column_stack([np.arange(len(ph)),p])
I=np.arange(16)
def lookup(table,u):
    angle,y=table
    if np.min(u)<-1e-10 or np.max(u)>angle[-1]+1e-10:raise ValueError('outside calibration')
    ix=np.clip(np.searchsorted(angle,u),8,len(angle)-8)[...,None]+I-8
    x=angle[ix]
    den=x[..., :,None]-x[...,None,:]
    den[...,I,I]=1
    weights=(np.asarray(u)[...,None,None]-x[...,None,:])/den
    weights[...,I,I]=1
    return np.einsum('...i,...ik->...k',np.prod(weights,axis=-1),y[ix])
class Clock:
    def __init__(self,table):
        self.table=table
        self.launch=None
        self.theta=0.
        self.H=0.
    def tick(self,row):
        v,p=state(row)
        if self.launch is None:
            self.launch=v.copy()
            self.last=np.vdot(v,v)
        z=np.vdot(self.launch,v)
        if abs(z)==0:raise ValueError('no phase')
        d=np.angle(z*self.last.conjugate())
        self.theta+=d
        a,p0=lookup(self.table,self.theta)
        residual=p-p0
        if hasattr(self,'a'):
            if d<=0 or a<=self.a:raise ValueError('backwards winding')
            change=.5*(self.previous+residual)*(a-self.a)
            if a-self.a+.046*change<=0:raise ValueError('backwards reading')
            self.H+=change
        self.last=z
        self.previous=residual
        self.a=a
        return a,a+.046*self.H
def trigger(rows,limits,seed):
    rng=np.random.default_rng(seed)
    v,_=state(rows[0]);last=np.vdot(v,v)
    yield 0
    advance=0.
    threshold=rng.uniform(*limits)
    for j,row in enumerate(rows[1:],1):
        u,_=state(row)
        z=np.vdot(v,u)
        advance+=np.angle(z*last.conjugate())
        last=z
        if advance>=threshold:
            yield j
            advance=0.
            threshold=rng.uniform(*limits)
