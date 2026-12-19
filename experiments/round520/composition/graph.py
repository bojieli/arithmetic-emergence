from itertools import product
import numpy as np
from numpy.linalg import eigvalsh
rng=np.random.default_rng(520)
V=np.array(list(product(range(5),repeat=4))) # x,y,z,w
N=len(V)
def code(V):return V%5@np.array([125,25,5,1])
def right(a,b,c,d):
    return code(V+[a,b,c,d]+V[:,0,None]*[0,0,b,0])
def left(a,b,c,d):
    return code(V+[a,b,c,d]+V[:,1,None]*[0,0,a,0])
X=right(1,0,0,0);Y=right(0,1,0,0);W=right(0,0,0,1)
def rectangle(a,b):
    return right(0,-b,0,0)[right(-a,0,0,0)[right(0,b,0,0)[right(a,0,0,0)]]]
for a,b in product(range(5),repeat=2):
    assert (rectangle(a,b)==right(0,0,a*b,0)).all()
for v in V:
    T=left(*v)
    assert all(np.array_equal(g[T],T[g]) for g in (X,Y,W))
print('verified rectangle outputs',25*N,'left translations',N)
if __name__=='__main__':
    i=np.tile(np.arange(N),3); j=np.r_[X,Y,W]
    L=np.diag(np.full(N,6))
    L[i,j]-=1;L[j,i]-=1
    M=L/8
    e=eigvalsh(M)
    print('Hessian nullity, lowest positive, trace of square',sum(abs(e)<1e-10),e[1],e@e)
    test=rng.normal(size=N);sign=rng.choice([-1.,1.],N)
    def edge(a,b,kind):
        u=(a*a-1)/2;v=(b*b-1)/2
        if kind=='orig':return (u-v)**2/16,a*(u-v)/8
        if kind=='f4':return (a**4-b**4)**2/256,a**3*(a**4-b**4)/32
        if kind=='fstar':
            D=u-v+(u**3-v**3)/8
            return D*D/16,a*(1+3*u**2/8)*D/8
        if kind=='six':return (u-v)**2*(u+v+1)/16,a*(u-v)*(3*a*a+b*b)/32
        if kind=='eight':return ((u-v)**2+(u-v)**4)/16,a*(u-v)*(1+2*(u-v)**2)/8
        if kind=='unsigned':return ((u-v)**2+(a-b)**4)/16,(a*(u-v)+2*(a-b)**3)/8
    def evalgraph(x,kind):
        E,W=edge(x[i],x[j],kind);_,Z=edge(x[j],x[i],kind)
        g=np.zeros(N,dtype=x.dtype)
        np.add.at(g,i,W);np.add.at(g,j,Z)
        return E.sum(),g
    for kind in ('orig','f4','fstar','six','eight','unsigned'):
        E,g=evalgraph(test,kind)
        E2,g2=evalgraph(sign*test,kind)
        T=left(1,3,2,4)
        assert max(abs(evalgraph(test[T],kind)[1]-g[T]))<1e-8
        assert abs(evalgraph(test+1j*1.e-22*sign,kind)[0].imag/1.e-22-g@sign)<1e-8
        h=evalgraph(1+1j*1.e-22*test,kind)[1].imag/1.e-22
        assert max(abs(h-M@test))<1e-10
        E0,g0=evalgraph(sign,kind)
        est=np.empty(N)
        total=g.sum()
        for a in range(N):
            z=test.copy();z[a]*=-1
            est[a]=(total-evalgraph(z,kind)[1].sum())/2
        print(kind,'energy',E,'sign error',max(abs(g2-sign*g)),'signed vacuum',E0,max(abs(g0)),'tomography err',max(abs(est-g)),'total',total)
        if kind!='unsigned':
            assert E0==0 and max(abs(g2-sign*g))<1e-10 and max(abs(est-g))<1e-9
        gaps=[]
        for x in [.5,1.,1.5]:
            h=evalgraph(x+1j*1.e-22*test,kind)[1].imag/1.e-22
            gaps.append(np.sqrt((h@test)/(test@M@test)))
        print('gap factors at .5,1,1.5',gaps)
        a,b,c=2.,1.,0.
        d=lambda a,b:np.sqrt(edge(a,b,kind)[0])
        print('edge norm composition defect',d(a,c)-d(a,b)-d(b,c))
