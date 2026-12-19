from symmetry import *
def test(N):
    V,M=graph(N)
    dz=V[:,2,None]-V[:,2]
    same=(V[:,0,None]==V[:,0])&(V[:,1,None]==V[:,1])&(V[:,3,None]==V[:,3])
    Ps=[same*np.cos(2*np.pi*k*dz/5)*(1+(k!=0))/5 for k in range(3)]
    F=np.eye(N)-2*Ps[1]
    C=np.diag(3*np.sum(M**2,axis=1)+6*np.diag(M)**2)
    # D_ij = sum A_iabc (F^⊗3 A_j)_abc
    D=np.zeros_like(M)
    mi=np.where(M)
    for i in range(N):
        a=np.where(M[i])[0]
        p,q=mi
        sel=(same[i,p]|same[i,q])
        p,q=p[sel],q[sel]
        W=F[a[:,None],q[None,:]]
        d=3*M[i,a,None]*M[p,q]*(F[i,p]*W**2+2*F[i,q]*F[a[:,None],p[None,:]]*W)
        np.add.at(D[i],p,d.sum(axis=0))
    R=(C+F@C@F+D@F+F@D.T)/4
    if N==25:
        A=np.zeros((N,)*4)
        for i,j in zip(*mi):
            for ix in [(i,i,j,j),(i,j,i,j),(i,j,j,i)]:A[ix]+=M[i,j]
        B=A
        for _ in range(4):
            B=np.tensordot(B,F,axes=(0,0))
        R0=((A+B)/2).reshape(N,-1)
        print('dense 25 vs sparse',abs(R0@R0.T-R).max())
    print('orig',np.unique(np.round(np.diag(C),9)))
    print('rev eigenvalues',np.unique(np.round(np.linalg.eigvalsh(R),9),return_counts=True))
    for k,P in enumerate(Ps):
        lam=np.sum(P*R)/np.trace(P)
        print('sector',k,lam,'error',abs(R@P-lam*P).max())
test(25)
test(625)
from itertools import product
from fractions import Fraction
for k in range(3):
    def t(j):return -1 if j%5 in (1,4) else 1
    e=sum(t(k)*t(i)*t(j)*t(k-i-j) for i,j in product(range(5),repeat=2))
    print('sector, signed sum, exact contraction',k,e,Fraction(342,64)*Fraction(25+e,50))
