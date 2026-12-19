"""Exact finite group equivariance tests, using integer toy fields for arithmetic exactness."""
from itertools import permutations,product
import random
def group():
    for p in permutations(range(3)):
        det=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
        for s in product((-1,1),repeat=3):
            if s[0]*s[1]*s[2]==det:yield tuple((p[i]+1)*s[i] for i in range(3))
def rot(R,x):return tuple((1 if a>0 else -1)*x[abs(a)-1]%5 for a in R)
def cross(x,y):return tuple((x[i-2]*y[i-1]-x[i-1]*y[i-2])%5 for i in range(3))
def add(x,y):return tuple((a+b)%5 for a,b in zip(x,y))
def step(x,z,e):return add(x,e),add(z,tuple(3*j for j in cross(x,e)))
def word(a,b):
    x=(3,1,2);z=(0,0,0)
    for j in range(3):
        e=(j+1)%3;f=(j+2)%3
        for axis,n in ((e,a),(f,b),(e,-a),(f,-b)):
            for _ in range(abs(n)):
                x,z=step(x,z,tuple(int(k==axis)*(1 if n>0 else -1) for k in range(3)))
    assert x==(3,1,2) and len(set(z))==1
    return z[0]
def scores(field):
    return (sum(a*c+b*d for a,b,c,d in field.values()),sum(a*d-b*c for a,b,c,d in field.values()))
def verify():
    V=list(product(range(5),repeat=3))
    E=[tuple(s*int(i==j)%5 for i in range(3)) for s in (1,-1) for j in range(3)]
    G=list(group());assert len(set(G))==24
    seed=random.Random(5501);seed.shuffle(G)
    # Same randomly relabeled pilot and signal. A toy full field permits exact integer sums.
    F={(x,z):[seed.randrange(-100,100) for _ in range(4)] for x in V for z in V}
    before=scores(F)
    for R in G:
        for x,e in product(V,E):
            a,b=step(x,(1,3,2),e)
            assert (rot(R,a),rot(R,b))==step(rot(R,x),rot(R,(1,3,2)),rot(R,e))
        mapped={v:rot(R,v) for v in V}
        moved={(mapped[x],mapped[z]):u for (x,z),u in F.items()}
        assert len(moved)==len(F) and scores(moved)==before
    orbit={n:{rot(R,(n,n,n)) for R in G} for n in range(5)}
    assert orbit[1]==orbit[4] and orbit[2]==orbit[3] and not orbit[1]&orbit[2]
    for a,b in product(range(-2,3),repeat=2):assert word(a,b)==a*b%5
    return dict(rotations=len(G),edge_tests=len(G)*len(V)*len(E),field_values_reindexed=len(G)*len(F),
                orbit_sizes=list(map(len,orbit.values())),scores=before)
if __name__=='__main__':print(verify())
