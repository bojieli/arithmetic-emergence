import numpy as np
from itertools import product
V=np.array(list(product(range(5),repeat=4)))
N=len(V)
I=np.eye(N)
def shift(a,b,c,d):
    return I[((V+[a,b,c,d]+V[:,0,None]*[0,0,b,0])%5)@[125,25,5,1]]
x,y,w=shift(1,0,0,0),shift(0,1,0,0),shift(0,0,0,1)
P=(x+x.T+y+y.T+w+w.T)/6
M=.75*(I-P)
m=np.linalg.eigvalsh(M)
assert m[1]>0 and abs(m[0])<1e-12
rng=np.random.default_rng(586)
ones=np.ones(N)
signs=[ones,ones-2*I[0],rng.choice([-1.,1.],N)]
def diagonal_control(X):
    return 1+P@(X*X),1+X*X
print('M min positive, max',m[1],m[-1])
print('rho, min speed, local force slope, cubic k^2, fifth k^4, centered fifth')
for rho in [.25,1.,2.]:
    r=1/(1+rho**2*m)
    coeff=np.array([np.mean(r**i) for i in [1,2,3]])
    witness=coeff@[1,-2,1]
    print(rho,np.sqrt(r.min()),*coeff,witness)
    err=0
    for s in signs:
        X=rho*s
        H=M*X[:,None]*X
        A=I+H
        u=np.linalg.solve(A,I[0])
        np.testing.assert_allclose([u[0],u@u,u@np.linalg.solve(A,u)],coeff,atol=1.e-10)
        a,b=diagonal_control(X)
        err=max(err,max(abs(a-b)),max(abs(A@s-s)))
        for q in (.03,1.):
            # The generalized eigenvalues follow from B=I, A=I+H.
            lowest=np.min((rho**2*m+q)*r)
            err=max(err,abs(lowest-q))
    print('max acoustic and equal-vacuum coefficient error',err)
    assert err<1.e-11 and witness>0
X=ones+I[0]
a,b=diagonal_control(X)
speed=np.sqrt(b/a)
witness=(b/a-1)**2/a
print('defect speed and witness, multiplicity')
for c,n in zip(*np.unique(speed.round(12),return_counts=True)):
    i=np.flatnonzero(speed.round(12)==c)[0]
    print(speed[i],witness[i],n)
assert np.count_nonzero(witness>1e-12)==7
# Defect reconstruction without sign symmetry, D has arbitrary symmetric coefficients of X_i^2 summing to zero.
K=x+x.T-2*I
D=lambda X: np.diag(K@(X*X)) + np.diag(K@(X*X))@P+P@np.diag(K@(X*X))
target=np.diag(K[:,0])+np.diag(K[:,0])@P+P@np.diag(K[:,0])
np.testing.assert_allclose(D(X)/3,target)
for s in signs:
    assert np.max(abs(D(s)))==0
# Exact pairwise-independent signs via ten Walsh bits. Mean SMS=.75 I.
W=np.array([[(-1)**(i&j).bit_count() for i in range(N)] for j in range(1024)],float)
np.testing.assert_allclose((W.T@W)/len(W),I)
R=I+.15*(x+x.T)
print('zero-amplitude inverse kinetic slope, averaged normalized mass moment, variance')
print(np.trace(R)/N, np.sum((M*(W.T@W/len(W)))*(R@R))/(.75*N),np.sum((R-I)**2)/N)
K=M*signs[-1][:,None]*signs[-1]
C=R-I
gap=np.trace(R@K@R)-2*np.trace(R@K)+np.trace(K)
print('normalized trace identity and norm',gap/N,np.trace(C@K@C)/N)
np.testing.assert_allclose(gap,np.trace(C@K@C))
