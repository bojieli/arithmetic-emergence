from itertools import product
from fractions import Fraction as Q
import numpy as np
V=list(product(range(5),repeat=3));ids={p:j for j,p in enumerate(V)}
def mul(x,y):
    a,b,c=V[x];u,v,w=V[y]
    return ids[(a+u)%5,(b+v)%5,(c+w+a*v)%5]
moves=np.array([[mul(i,j) for j in range(125)] for i in range(125)])
X,Y=25,5
tab=np.random.default_rng(718).permutation(np.repeat([81,169,324,484,841],25))
A=Q(int(tab.sum()),400*125)
def orbit(p):
    a=[p]
    for _ in range(4):a.append(mul(X,a[-1]))
    assert mul(X,a[-1])==p
    return a
def make():
    d=np.zeros(125,int)
    d[orbit(0)]=1;d[orbit(1)]=-1
    z=d@tab[moves]
    assert (z!=0).all()
    for bit,m in product([-1,1],[1,2,3]):
        assert np.array_equal(d[moves[X]],d)
        a=np.repeat(np.arange(125),m+bit*d)
        for j in range(5):
            assert np.array_equal(np.bincount(a,minlength=125),m+bit*d)
            assert np.array_equal(tab[moves[a]].sum(axis=0),m*int(tab.sum())+bit*z)
            a=moves[X,a]
    return z
alpha=make()
def sample(d,m):
    # Disordered transverse patterns on a 2D/3D periodic cube
    n=8
    rng=np.random.default_rng(977+d)
    iy=np.indices([n]*d)
    E=np.eye(n**d,dtype=complex).reshape((n,)*d+(-1,))
    eye=E.reshape(n**d,n**d)
    mat=[]
    for i in range(d):
        j=(i+1)%d
        sign=rng.choice([-1,1],size=(n,)*d)
        addr=list(iy);addr[i]=iy[i]*0;addr[j]=iy[j]//4
        chosen=sign[tuple(addr)]
        pat=np.array([1,-1,-1,1])[iy[j]%4]*chosen
        phi=chosen*np.array([0,-1,-1,0])[iy[j]%4]
        assert np.array_equal(2*phi-np.roll(phi,1,j)-np.roll(phi,-1,j),pat)
        assert np.array_equal(pat,np.roll(pat,1,i))
        coeff=float(A)+float(max(abs(alpha)))/(50000*m)*pat
        mat.append((coeff.ravel(),np.roll(E,-1,i).reshape(eye.shape)))
    for q in [.0001,.25,1.4,2.9]:
        phases=np.arange(1,d+1)*q/d
        L=np.zeros_like(eye)
        dL=[]
        for k,(b,R) in zip(phases,mat):
            S=np.exp(1j*k/n)*R
            L+=b[:,None]*(2*eye-S-S.conj().T)
            dL.append(-1j*b[:,None]*(S-S.conj().T))
        assert np.max(abs(L-L.conj().T))<1e-12
        e,u=np.linalg.eigh(L)
        co=np.stack([(u.conj()*(T@u)).sum(axis=0).real/(2*np.sqrt(e)) for T in dL])
        speeds=np.linalg.norm(co,axis=0)
        print('sample d, phases, peak speed, peak above lowest, mode',d,phases,max(speeds),max(speeds[1:]),np.argmax(speeds))
        assert max(speeds)<float(A)**.5+1e-4
if __name__=='__main__':
    print('A',A,'speed',float(A)**.5,'contrast',min(abs(alpha))/50000,max(abs(alpha))/50000)
    beta=Q(int(max(abs(alpha))),50000)
    assert beta/(2*(A-2*beta))<Q(1,12)
    print('checkerboard margin',float(beta/(2*(A-2*beta))),float(Q(1,12)))
    for d,m in [(2,2),(3,3)]:
        bound=Q(int(max(abs(alpha))),50000*m)
        c=A-2*bound
        assert d<=4
        # |<Lphi,|u|²>| <= 2 norm L0u + 2 <u,L0u>
        loss=2*bound*(1/c+1/(A-bound))
        assert loss<Q(1,4*d)
        print('certified d, m, contrast term, kinetic margin',d,m,float(loss),float(Q(1,4*d)))
        sample(d,m)
