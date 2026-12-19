# Exact rational finite-patch certificate. Nearest-axis shift stencil as a test of general construction.
from fractions import Fraction as Q
from event import core,coefs
from collections import defaultdict
H,L=map(Q,core.G[:2])
def conv(x,y):
    z=defaultdict(Q)
    for i,a in x.items():
        for j,b in y.items():z[i+j]+=a*b
    return dict(z)
A={-1:-1,0:2,1:-1}
V={0:1}
D=defaultdict(Q)
for c in coefs:
    V=conv(A,V)
    for i,q in V.items():D[i]+=Q(1,25)*Q(c)*q
assert sum(abs(a)for a in D.values())<L
for R in (1,5,17):
    d=max(D)
    def ball(r):return range(-r,r+1)
    phi={i:Q(int(i==0)) for i in range(-d,d)}
    for j in range(R+3*d+1):
        phi[j+d]=(H*phi[j]-sum(phi[j+i]*q for i,q in D.items()if i!=d))/D[d]
        if j:phi[-j-d]=(H*phi[-j]-sum(phi[-j+i]*q for i,q in D.items()if i!=-d))/D[-d]
    N=2*(R+4*d)+3
    def B(v,g):
        return [g*v[j]-sum(w*v[(j+i)%N]for i,w in D.items())for j in range(N)]
    def evolve(off):
        X={2:[Q(0)]*N,3:[phi.get(j,Q(0)) for j in ball(N//2)]}
        def step(t,inc):
            return [a-b for a,b in zip(B(X[t],Q(core.G[(t+off)%4])),X[t-inc])]
        X[1]=step(2,-1)
        X[0]=step(1,-1)
        for t in range(3,7):X[t+1]=step(t,1)
        return X
    x,y=evolve(0),evolve(1)
    assert all(x[t][j+N//2]==y[t][j+N//2] for j in ball(R) for t in range(7))
    gap=abs(x[7][N//2]-y[7][N//2])
    assert gap==(H-L)**2
    print('exact radius',R,'N',N,'first seven field patches agree, next central difference',float(gap))
