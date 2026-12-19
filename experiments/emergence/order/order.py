"""Strip locations and simultaneity from a dependency graph. Reconstruct a graph; test separate wave responses."""
from itertools import product
from collections import Counter,deque
from pathlib import Path
import random,json
def geometry(q):
    coords=list(product(range(q),repeat=3))
    index={u:i for i,u in enumerate(coords)}
    return [{index[(a%q,b%q,c%q)] for a,b,c in ((x+1,y,z),(x-1,y,z),(x,y+1,z+x),(x,y-1,z-x))} for x,y,z in coords]
def recover(edges):
    # Only input is directed, inter-layer dependencies. No ranks or coordinates.
    pred={v:set() for v in edges}
    for u,ws in edges.items():
        for w in ws:pred[w].add(u)
    rem={v:len(ws) for v,ws in pred.items()}
    shell=[{v for v,d in rem.items() if d==0}]
    while True:
        ready=set()
        for x in shell[-1]:
            for v in edges[x]:
                rem[v]-=1
                if rem[v]==0:ready.add(v)
        if not ready:break
        shell.append(ready)
    assert sum(map(len,shell))==len(edges)
    addr={v:v for v in shell[0]}; hist=Counter();replicas=[]
    for a,b in zip(shell,shell[1:]):
        pairs={}
        for v in a:
            scores={}
            for w in edges[v]:
                scores[w]=sum(len(edges[v]&edges[u])-1 for u in pred[w] if u!=v)
                hist[scores[w]]+=1
            winners=[w for w in scores if scores[w]==max(scores.values())]
            if len(winners)!=1:return None,hist
            w=winners[0];pairs[v]=w;addr[w]=addr[v]
        assert set(pairs.values())==b
        replicas.append({addr[v]:{addr[u] for u in edges[v]}-{addr[v]} for v in a})
    assert all(h==replicas[0] for h in replicas)
    return (shell,addr,replicas[0]),hist
def distance(adj,source):
    Q=deque([source]);d={source:0}
    while Q:
        v=Q.popleft()
        for j in adj[v]:
            if j not in d:d[j]=d[v]+1;Q.append(j)
    return d
def step(a,b,x,adj): # exact integer scaling
    assert sum(a[j] for j in adj[x])%4==0
    b[x]+=sum(a[j] for j in adj[x])//4-a[x]
def run(q,seed):
    rng=random.Random(seed)
    G=geometry(q);N=len(G);K=10
    ids=rng.sample(range(30*K*N),K*N)
    E={u:set() for u in ids}
    for j in range(K-1):
        for i,J in enumerate(G):E[ids[j*N+i]]={ids[(j+1)*N+w] for w in J|{i}}
    found,hist=recover(E)
    shells,addr,graph=found
    assert all(addr[ids[i]]==ids[i%N] for i in range(K*N))
    assert all(shells[j]==set(ids[j*N:(j+1)*N]) for j in range(K))
    assert all(graph[ids[i]]=={ids[x] for x in G[i]} for i in range(N))
    # A new impulse experiment, independent of reconstruction. All n*n pairs.
    # Wave value at first arrival = (# shortest paths)/4^distance.
    pairs=0;maxd=0
    for i in range(N):
        pred=distance(graph,ids[i]);length=max(pred.values());maxd=max(maxd,length)
        a=[0]*N;b=a.copy();a[i]=4**length
        seen={i:0}
        for t in range(1,length+1):
            for j in range(N):step(a,b,j,G)
            for j in range(N):
                a[j]+=b[j]
                if a[j]:seen.setdefault(j,t)
        assert all(seen[j]==pred[ids[j]] for j in range(N))
        pairs+=N
    init=[[rng.randrange(-9,10)*4**(K//2) for i in range(N)] for _ in range(2)]
    def execute(events):
        a,b=[v.copy() for v in init]
        for e in events:
            i=e%N
            if e//N%2:a[i]+=b[i]
            else:step(a,b,i,G)
        return a,b
    target=execute(range(K*N))
    idx={v:i for i,v in enumerate(ids)}
    inversions=[]
    for _ in range(30):
        remaining=Counter(w for row in E.values() for w in row)
        ready=list(shells[0]);order=[]
        while ready:
            k=rng.randrange(len(ready));ready[k],ready[-1]=ready[-1],ready[k]
            v=ready.pop();order.append(idx[v])
            for w in E[v]:
                remaining[w]-=1
                if remaining[w]==0: ready.append(w)
        assert len(order)==K*N and execute(order)==target
        inversions.append(sum(a//N>b//N for a,b in zip(order,order[1:])))
    broken=[]
    for i in rng.sample(range(N),30):
        # move first drift across its own kick only
        seq=[j for j in range(N) if j!=i]+[N+i,i]+[j+N for j in range(N) if j!=i]+list(range(2*N,N*K))
        broken.append(execute(seq)!=target)
    # A fully connected graph has ambiguous persistence: every correspondence scores equally.
    assert recover({i:set(range(6,12)) if i<6 else set() for i in range(12)})[0] is None
    return dict(q=q,sites=N,events=len(E),recovered_links=2*N,ambiguity_control='abstained',scores=dict(hist),
                ordered_pairs=pairs,max_hop=maxd,schedules=len(inversions),min_layer_descents=min(inversions),
                change_on_violation=sum(broken),violation_trials=len(broken))
if __name__=='__main__':
    result=[run(q,812+q) for q in [5,7,9]]
    print(result)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
