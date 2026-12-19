"""Integer link dynamics. Standard library, Python 3.9+."""
import math,cmath,json,random
from itertools import product
from pathlib import Path
if not __debug__:raise RuntimeError("enable assertions")
def rep(x,q):return (x+q//2)%q-q//2
def rnd(x,d):return (1 if x>=0 else -1)*((abs(x)+(d-1)//2)//d)
def scale(V,d):return [[rnd(x,d) for x in row] for row in V]
def add(U,V,s=1):
    return [[x+s*y for x,y in zip(u,v)] for u,v in zip(U,V)]
def center(V,q):return [[rep(x,q) for x in u] for u in V]
def vmax(V):return max(abs(x) for u in V for x in u)
def ops(n,q,sector=None):
    if sector:
        fwd=[[(j+d)%n for j in range(n)] for d in sector]
    else:
        fwd=[]
        for i in range(3):
            row=[]
            for x in product(range(n),repeat=3):
                y=list(x);y[i]=(y[i]+1)%n
                row.append((y[0]*n+y[1])*n+y[2])
            fwd.append(row)
    bwd=[]
    for perm in fwd:
        inv=[0]*len(perm)
        for i,j in enumerate(perm):inv[j]=i
        bwd.append(inv)
    def D(i,u,t=False):return [u[j]-x for j,x in zip((bwd if t else fwd)[i],u)]
    def grad(u):return [D(i,u) for i in range(3)]
    def div(V,t=False):return [sum(row) for row in zip(*(D(i,V[i],t) for i in range(3)))]
    def curl(V,t=False):
        s=-1 if t else 1
        return [[s*(x-y) for x,y in zip(D(i-2,V[i-1],t),D(i-1,V[i-2],t))] for i in range(3)]
    def B(A):return center(curl(A),q)
    def step(A,E,J=None,reverse=False):
        if reverse:A=center(add(A,scale(E,2)),q)
        kick=curl(scale(B(A),2),True)
        if J is not None:kick=add(kick,J,-1)
        E=center(add(E,kick,-1 if reverse else 1),q)
        if not reverse:A=center(add(A,scale(E,2),-1),q)
        return A,E
    return B,grad,div,curl,step

def stress():
    n=5;q=101;size=n**3
    B,grad,div,_,step=ops(n,q)
    seed=random.Random(970144)
    def rand():return [seed.randrange(-q//2+1,q//2+1) for _ in range(size)]
    def V():return [rand() for _ in range(3)]
    A,E=V(),V()
    A0,E0=A,E
    G=grad(rand());A2=center(add(A,G),q);E2=E
    rho=[rep(x,q) for x in div(E,True)]
    currents=[V() for _ in range(32)]
    wraps=0
    for J in currents:
        rho=[rep(x-y,q) for x,y in zip(rho,div(J,True))]
        A,E=step(A,E,J)
        A2,E2=step(A2,E2,J)
        assert A2==center(add(A,G),q) and E2==E and B(A2)==B(A)
        assert rho==[rep(x,q) for x in div(E,True)]
        assert all(x%q==0 for x in div(B(A)))
        wraps+=sum(x!=0 for x in div(B(A)))
    for J in reversed(currents):A,E=step(A,E,J,True)
    assert A==A0 and E==E0
    return dict(n=n,q=q,steps=len(currents),checks_passed=True,nonzero_integer_div_B=wraps)

def source():
    n=7;q=1000003
    B,grad,div,_,step=ops(n,q)
    A=E=[[0]*n**3 for _ in range(3)]
    rho=[0]*n**3
    path=[(0,0),(1,n*n),(2,n*n+n)]
    for i,j in path+[(0,None)]*8:
        J=[[0]*n**3 for _ in range(3)]
        if j is not None:J[i][j]=1000
        rho=[x-y for x,y in zip(rho,div(J,True))]
        A,E=step(A,E,J)
        assert rho==div(E,True) and not any(div(B(A)))
    assert rho[0]==1000 and rho[n*n+n+1]==-1000 and sum(map(abs,rho))==2000
    return dict(n=n,q=q,nonzero_charges=[(j,x) for j,x in enumerate(rho) if x],peak_B=vmax(B(A)))

def static():
    n=q=7;B,_,_,_,step=ops(n,q)
    zero=[0]*n**3
    E=[zero]*3
    A=[zero,[rep(2*(j//(n*n)),q) for j in range(n**3)],zero]
    assert B(A)==[zero,zero,[2]*n**3] and step(A,E)==(A,E)
    return dict(n=n,q=q,xy_flux=2,stationary=True)

def dot(x,y):return sum(a.conjugate()*b for a,b in zip(x,y))
def cross(x,y):return tuple(x[j-2]*y[j-1]-x[j-1]*y[j-2] for j in range(3))
def norm(x):return math.sqrt(dot(x,x).real)
def unit(x):return tuple(a/norm(x) for a in x)
def run(n,q):
    d=(1,2,-1)
    B,_,div,curl,step=ops(n,q,d)
    z=[cmath.exp(1j*math.tau*j/n) for j in range(n)]
    xi=tuple(z[t]-1 for t in d)
    p=norm(xi)
    f=unit((-xi[1].conjugate(),xi[0].conjugate(),0j))
    g=unit(tuple(x.conjugate() for x in cross(xi,f)))
    target=[cross(xi,u) for u in (f,g)]
    amp=q/16
    T=n//2
    continuum=math.cos(math.pi*math.sqrt(6)/2)
    lattice=math.cos(T*2*math.asin(p/4))
    cols=[];peak=0;errors=[]
    for b,u in zip(target,(f,g)):
        A=[[round(amp*(x*y).real) for y in z] for x in u]
        E=[[-x for x in row] for row in curl(scale(B(A),4),True)]
        for j in range(T+1):
            assert not any(div(E,True)) and not any(div(B(A)))
            assert B(A)==curl(A)
            peak=max(peak,vmax(E),vmax(B(A)),vmax(A))
            if j<T:
                A,E=step(A,E)
        assert peak<q/6
        measured=[2*dot(z,row)/n/amp for row in B(A)]
        cols.append([dot(t,measured)/(p*p) for t in target])
        errors.append(max(abs(x/amp-lattice*(v*y).real) for row,v in zip(B(A),b) for x,y in zip(row,z))/p)
    mat=cols
    err=lambda c:max(abs(x-c*(i==j)) for i,col in enumerate(mat) for j,x in enumerate(col))
    det=abs(mat[0][0]*mat[1][1]-mat[0][1]*mat[1][0])
    return dict(n=n,q=q,steps=T,amplitude=mat[0][0].real,continuum=continuum,lattice=lattice,
                determinant=det,continuum_matrix_error=err(continuum),lattice_matrix_error=err(lattice),
                full_B_error=max(errors),peak_over_q=peak/q)
def frozen(n=256,q=257):
    B,_,_,_,step=ops(n,q,(1,0,0))
    A=[[0]*n,[round(q/16*math.cos(math.tau*j/n)) for j in range(n)],[0]*n]
    E=[[0]*n for _ in range(3)]
    assert vmax(B(A))==1 and step(A,E)==(A,E)
    return dict(n=n,q=q,peak_B=1,stationary=True)
if __name__=='__main__':
    data=dict(static=static(),frozen=frozen(),stress=stress(),source=source(),
              refinement=[run(n,n**4+1) for n in (16,32,64,128,256)],
              fixed_q=[run(n,257) for n in (16,32,64,128,256)])
    errs=[v["continuum_matrix_error"] for v in data["refinement"]]
    assert all(3.8<x/y<4.2 for x,y in zip(errs,errs[1:]))
    assert data["fixed_q"][-1]["continuum_matrix_error"]>1
    print(errs)
    Path(__file__).with_name('results.json').write_text(json.dumps(data,indent=2)+'\n')
