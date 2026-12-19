import numpy as np
rng=np.random.default_rng(396)
for d in [2,3,4]:
 n=35 if d<4 else 20
 shape=(n,)*d
 z=np.arange(5)
 x=np.arange(n).reshape((n,)+(1,)*(d-1))
 def shift(q,axis,j):
    a=np.roll(q,-j,axis)
    return np.take_along_axis(a,(z+j*x[...,None])%5,axis=-1) if axis==1 else a
 def M(q):
    out=2*d*q
    for axis in range(d):
        for j,c in zip([1,4,6,9,11,14,16],[73920,13860,-9240,-2464,2016,264,-231]):
            out-=c/78125*(shift(q,axis,j)+shift(q,axis,-j))
    return out/8
 def G(q):
    out=0
    for axis in range(d):
        t=2*q-np.roll(q,5,axis)-np.roll(q,-5,axis)
        out=out+t/25+(2*t-np.roll(t,5,axis)-np.roll(t,-5,axis))/300
    return out
 def Mr(q,r):
    out=2*d*q.astype(complex)
    for axis in range(d):
        for j,c in zip([1,4,6,9,11,14,16],[73920,13860,-9240,-2464,2016,264,-231]):
            phase=np.exp(2j*np.pi*r*((j*x)%5)/5) if axis==1 else 1
            out-=c/78125*(np.roll(q,-j,axis)*phase+np.roll(q,j,axis)*phase.conjugate())
    return out/8
 dot=lambda a,b: np.vdot(a,b).real
 for r in (1,2):
    u=rng.normal(size=shape)+1j*rng.normal(size=shape)
    S=rng.normal(size=shape)
    q=S[...,None]+np.sqrt(2)*np.real(u[...,None]*np.exp(2j*np.pi*z*r/5))
    F=q+.5*q*q
    lhs=(dot(F,M(F))+dot(q,G(q)))/10
    Y=S+.5*S*S+.5*abs(u)**2
    H=Mr(u,r)
    rhs=.5*dot(u,H+G(u))+.5*dot(S,G(S))+dot(S*u,H)+.5*dot(Y,Mr(Y,0))+.5*dot(S*u,Mr(S*u,r))+dot(u*u,Mr(u*u,2*r))/16
    print(d,r,lhs,rhs,abs(1-rhs/lhs))
    assert abs(1-rhs/lhs)<1e-13
