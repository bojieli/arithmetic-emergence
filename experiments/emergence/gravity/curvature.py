"""Causal-order and weighted metric tests. Python 3.10+, standard library."""
from collections import deque
import json, heapq,random,itertools
from pathlib import Path
from fractions import Fraction
from gravity import nbr

def ball():
    s=(0,0,0)
    ids={s:0}
    q=deque([(s,0)])
    while q:
        v,r=q.popleft()
        if r==18:continue
        for w in nbr(v,'H'):
            if w not in ids:
                ids[w]=len(ids);q.append((w,r+1))
    G={u:tuple(ids[w] for w in nbr(v,'H') if w in ids) for v,u in ids.items()}
    return G,[ids[(i,0,0)] for i in range(10)]
def classify(G,points,A,gain,c):
    s=points[0]
    # Source is one marked vertex. Infer compact field by BFS, without coordinates.
    U={s:4*A}
    q=deque([s])
    while q:
        v=q.popleft()
        if U[v]<=A:continue
        for w in G[v]:
            if w not in U:
                U[w]=U[v]-A;q.append(w)
    def cost(x,y):return c*(10+gain*(U.get(x,0)+U.get(y,0)))
    def dijkstra(v,targets=None,budget=None):
        H=[(0,v)];dist={v:0};done=set()
        while H:
            d,u=heapq.heappop(H)
            if d!=dist[u]:continue
            if budget!=None and d>budget:break
            assert len(G[u])==4 # finite truncation is never reached
            done.add(u)
            if targets is not None and targets<=done:break
            for w in G[u]:
                cand=d+cost(u,w)
                if cand<dist.get(w,10**10):
                    dist[w]=cand;heapq.heappush(H,(cand,w))
        assert targets is None or targets<=done
        return {u:dist[u] for u in done}
    tau=cost(points[8],points[9])
    # Rescale observation times under global time-unit changes.
    d0=dijkstra(s,budget=9*tau//2)
    # Endpoints (s,0) and (s,9 tau). Mid-slice and full diamond measure.
    mass=sum(9*tau-2*x for x in d0.values())
    def pack(x):return {'frac':str(x),'value':float(x)}
    def curvature(x,y):
        # Half-lazy one-step kernel represented by 8 equal atoms.
        left=[x]*4+list(G[x]);right=[y]*4+list(G[y])
        D={v:dijkstra(v,targets=set(right)) for v in set(left)}
        assert D[x][y]==cost(x,y)
        f={0:0}
        for v in left:
            g={}
            for mask,z in f.items():
                for j,u in enumerate(right):
                    bit=1<<j
                    if not mask&bit:
                        g[mask|bit]=min(g.get(mask|bit,10**10),z+D[v][u])
            f=g
        best=f[255]
        if x==s:
            # Independent assignment enumeration at the source; only first 4 distinct slots matter.
            direct=min(sum(D[v][u] for v,u in zip(left,p)) for p in itertools.permutations(right))
            assert best==direct
        return pack(1-Fraction(best,8*D[x][y]))
    return dict(mid=len(d0),volume=pack(Fraction(mass,tau)),
                ray4_visible_at_midpoint=points[4] in d0,
                ticks=sum(1 for d in d0.values() for j in range(10) if d<=min(j,9-j)*tau),
                kappa=[curvature(points[i],points[i+1]) for i in [0,1,2,3,4,5,8]])
def main():
    G,points=ball()
    perm=list(G);random.Random(389).shuffle(perm)
    R={perm[x]:tuple(perm[v] for v in reversed(n)) for x,n in G.items()}
    rows={}
    for gain,A in [(0,0),(0,1),(0,2),(1,0),(1,1),(1,2)]:
        x=classify(G,points,A,gain,1)
        assert x==classify(R,[perm[v] for v in points],A,gain,1)
        assert x==classify(G,points,A,gain,3)
        rows[f'g{gain}_A{A}']=x
        print(gain,A,x['mid'],x['ticks'],x['volume'],[k['frac'] for k in x['kappa']])
    base=rows['g0_A0']
    for r in ['g0_A1','g0_A2','g1_A0']:assert rows[r]==base
    assert base['mid']==rows['g1_A0']['mid']>rows['g1_A1']['mid']>rows['g1_A2']['mid']
    for a in ['g1_A1','g1_A2']:
        assert rows[a]['kappa'][0]!=base['kappa'][0]
        assert rows[a]['kappa'][-1]==base['kappa'][-1]
        assert not rows[a]['ray4_visible_at_midpoint']
    assert base['ray4_visible_at_midpoint']
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(radii=[0,1,2,3,4,5,8],rows=rows),indent=2)+'\n')
if __name__=='__main__':main()
