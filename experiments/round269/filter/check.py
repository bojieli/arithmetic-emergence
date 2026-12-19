from compact import representative
from itertools import product
from collections import Counter
from fractions import Fraction
from math import cos, pi, sqrt
Z=(0,0,0)
space=list(product(range(5),repeat=3))
center=list(product(range(-2,3),repeat=3))
def auto(points):
    assert len(points)==125 and set(tuple(z%5 for z in x)for x in points)==set(space)
    return Counter(tuple(i-j for i,j in zip(x,y))for x in points for y in points)
def check(name,K,grid=True,stationary=True):
    assert all(K[u]>0 and K[u]==K[tuple(-a for a in u)]for u in K)
    N=sum(K.values())
    mass=Counter();first=Counter()
    for u,w in K.items():
        r=tuple(x%5 for x in u)
        mass[r]+=w
        for j,x in enumerate(u):first[r,j]+=w*x
    assert (len(mass)==125 and len(set(mass.values()))==1)==grid
    assert all(z==0 for z in first.values())==stationary
    R=max(max(map(abs,u))for u in K)
    L=max(sum(map(abs,u))for u in K)
    B=max(sum(x*x for x in u)for u in K)
    trace=Fraction(sum(w*sum(x*x for x in u)for u,w in K.items()),N)
    print(name,len(K),R,L,B,str(trace),grid,stationary)
    return R,L,B,trace
print('kernel taps radius_inf radius_1 radius_2_squared trace uniform_fold zero_folded_first')
assert check('box',Counter(center),True,False)==(2,6,12,6)
T=auto(center)
assert check('triangle',T)==(4,12,48,12)
for (x,y,z),w in T.items():assert w==(5-abs(x))*(5-abs(y))*(5-abs(z))
# Basis of symmetric Laurent polynomials modulo the cyclotomic root relation.
# Fold along one axis and separately fold its first moment.
def rank(A):
    A=[[Fraction(x)for x in row]for row in A]
    n=0
    for j in range(len(A[0])):
        i=next((i for i in range(n,len(A))if A[i][j]),None)
        if i==None:continue
        A[n],A[i]=A[i],A[n];p=A[n][j]
        A[n]=[v/p for v in A[n]]
        for i in range(n+1,len(A)):
            A[i]=[x-A[i][j]*y for x,y in zip(A[i],A[n])]
        n+=1
    return n
for R in range(2,6):
    B=list(range(-R,R+1))
    M=[[int(i%5==r)-int(i%5==0) for i in B]for r in range(1,5)]
    M+=[[i*int(i%5==r) for i in B]for r in range(5)]
    # Folded first moment zero includes derivative at origin from self-adjointness.
    n=len(B)-rank(M)
    assert n==[0,0,1,2][R-2]
    print('radius',R,'dimension of homogeneous 1D mass-equality and moment nullspace',n)
# A sum of normalized squared amplitudes with a single site moved each time.
K=T.copy()
for ax in range(3):
    for sign in [-1,1]:
        a=tuple(-2*sign*(j==ax)for j in range(3))
        b=tuple(3*sign*(j==ax)for j in range(3))
        K+=auto([q if q!=a else b for q in center])
assert check('isolated',K)[0]==5
# Signed-axis average of a box on a body diagonal, then self-convolution.
diag=Counter()
for s in product([-1,1],repeat=3):
    for i,j in product(range(5),repeat=2):
        diag[tuple((i-j)*v for v in s)]+=1
check('axis_only',diag,False,True)
assert Fraction(sum(w for (x,y,z),w in diag.items()if (x+y)%5==0),sum(diag.values()))==Fraction(3,5)
# Radius-4 perturbation that is nonnegative on a sampled grid but negative between samples.
P=Counter({u:200*w for u,w in T.items()})
for u in T:
    for j in range(3):
        x,y,z=u[j],u[j-1],u[j-2]
        def h(x):return int(abs(x)==2)-int(abs(x)==3)
        P[u]+=h(x)*h(y)*(5-abs(z))
assert check('perturb',P)==(4,12,48,12)
def D(x):return 1+2*cos(x)+2*cos(2*x)
def A(x):return D(x)**2
def G(x):return (2-2*cos(x))*D(x)
def f(x,y,z):
    return (A(x)*A(y)*A(z)+(G(x)*G(y)*A(z)+G(y)*G(z)*A(x)+G(z)*G(x)*A(y))/200)/15625
def direct(K,x,y,z):
    return sum(w*cos(i*x+j*y+k*z)for (i,j,k),w in K.items())/sum(K.values())
for a in [(.1,.2,1.5),(.4,.5,.6),(2*pi/5+.005,2*pi/5-.005,0)]:
    assert abs(f(*a)-direct(P,*a))<1e-14
v=f(*a)
assert v<0
print('off_grid_negative',format(v,'.7g'))
for N in [20,40]:
    t=[2*pi*j/N for j in range(N)if j==0 or j%(N//5)]
    low=min(f(*a)for a in product(t,repeat=3))
    print('minimum sampled away from alias planes',N,format(low,'.7g'))
    assert low>0
q=representative(2,47)
assert sorted(tuple(x%5 for x in u)for u in q)==space
R,L,B,trace=check('compact',auto(q))
assert R==6 and L<12 and B<48 and trace>12
print('compact changes from [0,4]^3',sorted(set(q)-set(space)))
# Position-dependent B diag(w) B. Cell weights are 125 w, with w=2 at origin
# replaced here by exact w=1+(indicator-zero minus 1/125).
def weighted_row(i):
    K=Counter()
    for q in center:
        w=124+125*int(all((a+b)%5==0 for a,b in zip(i,q)))
        for p in center:K[tuple(a+b for a,b in zip(p,q))]+=w
    return K
row0=weighted_row(Z);row1=weighted_row((1,0,0))
for K in (row0,row1):
    assert sum(K.values())==125**3
    mass=Counter()
    for u,w in K.items():mass[tuple(x%5 for x in u)]+=w
    assert set(mass.values())=={125**2}
assert row0!=row1 and row0[1,0,0]==row1[-1,0,0]
key=next(k for k in row0 if row0[k]!=row1[k])
print('position dependent example, unequal row weights at',key,row0[key],row1[key])
