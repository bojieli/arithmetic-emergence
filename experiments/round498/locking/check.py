from itertools import product
# Exhaustive handshake liveness over a ring of 3 layers with two sites, all-to-all across successive layers.
pairs=[(2*a+i,2*((a+1)%3)+j)for a,i,j in product(range(3),range(2),range(2))]
masks=[sum(1<<k for k,e in enumerate(pairs) if v in e)for v in range(6)]
incoming=[sum(1<<k for k,(a,b) in enumerate(pairs) if v==b)for v in range(6)]
def enabled(x):
    return [v for v in range(6) if x&masks[v]==incoming[v]]
def acyclic(x):
    reach=[set()for _ in range(6)]
    for k,(a,b) in enumerate(pairs):
        if x>>k&1:a,b=b,a
        reach[a].add(b)
    for v in range(6):
        for u in range(6):
            if v in reach[u]:reach[u]|=reach[v]
    return not any(v in reach[v]for v in range(6))
from functools import lru_cache
@lru_cache(None)
def completes(x,used=0):
    if used==63:return True
    return any(completes(x^masks[v],used|(1<<v))for v in enabled(x)if not (used>>v&1))
A=B=C=E=0
for x in range(1<<12):
    a=acyclic(x); b=completes(x)
    assert a==b
    A+=a
    B+=not enabled(x)
    C+=bool(enabled(x)) and not a
    for v in enabled(x):
        assert a==acyclic(x^masks[v])
        E+=1
        for u in enabled(x):
            if u!=v:assert u in enabled(x^masks[v])
print('acyclic',A,'stalled',B,'latent blockage',C,'legal firings',E)

# R349 full pipeline, one erased central packet on the wrap.
from event import *
rng=random.Random(349)
field=lambda:[complex(rng.uniform(-1,1),rng.uniform(-1,1))for _ in range(N)]
x,v=field(),field()
rows=[list(w.items())for w in graph(1,points[0])]
ref=plain(rows,x,v)
def trialfault(empty):
    actors,loaders=wire(rows,x,v)
    for u in loaders:assert u.fire()
    port=actors[0].read[0][0]
    actors[0].inbox[port]=None if empty else (0.,0.,0.,0.)
    count=0
    for sweep in range(32):
        before=count
        for a in actors:
            result=a.fire()
            if result:
                count+=1
                if not empty and a==actors[3*N] and sweep==0:
                    err=abs(result[0]-ref[0][0])
                    print('bad payload first-site first-tick error',err)
                    assert err>1e-6
        if count==before:break
    print('erased'if empty else 'zeroed','sweeps',sweep+1,'firings',count)
    if empty:assert count==before and count>0
    else:assert count==32*16*N
trialfault(True)
trialfault(False)
