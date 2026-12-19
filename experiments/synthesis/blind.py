"""An interface test without a designated target gate or coordinate labels."""
from itertools import product,permutations
from collections import deque
from pathlib import Path
import json,random
if not __debug__:raise RuntimeError('Enable assertions')
def mul(x,y):return tuple(x[t] for t in y)
def inv(x):
    v=list(x)
    for i,j in enumerate(x):v[j]=i
    return tuple(v)
def conjugate(x,y):return mul(x,mul(y,inv(x)))
def comm(x,y):return mul(conjugate(x,y),inv(y))
def commute(x,y):return all(x[t]==y[s] for s,t in zip(x,y))
def powers(c):
    ident=tuple(range(len(c)));r=[ident];v=c
    while v!=ident:r.append(v);v=mul(c,v)
    return r
def find(G):
    # Find central commutators of pairs, central here relative to that pair.
    candidates=[]
    for g,h in permutations(G,2):
        c=comm(g,h)
        if not (commute(g,c) and commute(h,c)):continue
        labels=powers(c)
        if len(labels)<2:continue
        # Enumerate conjugates, keeping their routing maps.
        route={c:labels[0]};queue=deque([c])
        while queue:
            x=queue.popleft()
            for t in G:
                y=conjugate(t,x)
                if y not in route:
                    route[y]=mul(t,route[x]);queue.append(y)
        eligible=[v for v in route if commute(v,c)]
        found=None
        for x in eligible:
            for y in eligible:
                if all(x[j]==c[y[i]] for i,j in zip(x,y)):
                    found=(route[x],route[y]);break
            if found:break
        candidates.append((c,labels,found))
    return candidates
def fixture(q,s,seed):
    rng=random.Random(seed)
    states=list(product(range(q),repeat=3));rng.shuffle(states)
    rank={x:i for i,x in enumerate(states)}
    X=tuple(rank[((x+y)%q,y,z)] for x,y,z in states)
    Y=tuple(rank[(x,(y+z)%q,z)] for x,y,z in states)
    P=tuple(rank[tuple(v[j] for j in s)] for v in states)
    G=[X,Y,P];rng.shuffle(G)
    return G,comm(X,Y)
def main():
    out=[]
    for q in (2,3,4,5,6,7):
        for s in permutations(range(3)):
            G,secret=fixture(q,s,1177+q)
            candidates=find(G)
            good=[x for x in candidates if x[2]]
            assert secret in [c for c,_,_ in candidates]
            assert any(c==secret for c,_,_ in good)==(s in [(1,2,0),(2,0,1),(2,1,0)])
            tests=0
            for c,L,(F,J) in good:
                def M(x,y):return comm(conjugate(F,x),conjugate(J,y))
                for i,j in product(range(len(L)),repeat=2):
                    v=M(L[i],L[j])
                    assert v==L[i*j%len(L)]
                    assert M(v,mul(L[i],c))==L[i*j*(i+1)%len(L)]
                    tests+=1
            out.append(dict(q=q,control=''.join(str(x+1) for x in s),candidate_orders=[len(l) for c,l,p in candidates],
                            reusable_orders=[len(l) for c,l,p in good],distinct_units=len(set(c for c,l,p in good)),tests=tests))
    print('total',sum(x['tests'] for x in out),'machines',sum(bool(x['tests']) for x in out))
    (Path(__file__).resolve().parent/'blind.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
