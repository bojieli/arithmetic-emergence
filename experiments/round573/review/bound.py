import numpy as np
rng=np.random.default_rng(573)
q=rng.uniform(-np.pi,np.pi,(200000,3))
n=rng.normal(size=q.shape);n/=np.linalg.norm(n,axis=1)[:,None]
def evaluate(q):
    a=2*(1-np.cos(5*q)).sum(axis=1)/25
    C=(3+np.cos(q[:,2]))/4
    return abs(np.sqrt(a*C).imag)
for d in [.5,.25,.1,.05,.025,.0125,.005]:
    bound=.4*np.sinh(2.5*d)*np.sqrt((3+np.cosh(d))/4)
    rate=evaluate(q+1j*d*n)
    z=np.zeros((1,3),dtype=complex);z[0,-1]=1j*d
    ratio=evaluate(z)[0]/bound
    print(d,'sampled max ratio',max(rate)/bound,'attained',ratio,'quadratic excess',(bound/d-1)/d**2,'limit',53/48)
    assert max(rate)<=bound and abs(ratio-1)<1e-11
# Independently compute the rank by factorizing along the w variable and Gaussian elimination over GF(2)
basis={};cols=[]
x,y,t,w=np.indices((5,)*4).reshape(4,-1)
for s in [1,-1]:
    for a,b,c in np.ndindex(5,5,5):
        m=(t+a*x+b*y+c+s*w)%5==0
        cols.append(m)
        q=sum(1<<int(i) for i in np.flatnonzero(m))
        while q:
            deg=q.bit_length()
            if deg not in basis:basis[deg]=q;break
            q^=basis[deg]
    print('s',s,'rank',len(basis),'patterns',len(set(tuple(u)for u in np.column_stack(cols))))
