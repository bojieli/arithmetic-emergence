"""Finite and infinite lifts of a three-state rotor. Python 3.10+."""
import heapq, math, json
from functools import lru_cache
from pathlib import Path
def toll(j,k,L):
    return L if min(j,k)%3==2 else 1

def dijkstra(L,P,r,direct):
    # The reduced traversal only records which edit sites were visited.
    start=(0,(0,0,0) if direct else 1)
    d={start:0};queue=[(0,start)]
    while queue:
        t,state=heapq.heappop(queue)
        if t!=d[state]:continue
        j,x=state
        for s in [-1,1]:
            n=j+s
            k=n%(3*P) if P else n
            y=x if direct else x|(1<<(k%3))
            options=[((k,y),t+toll(j,n,L))]
            if direct:
                a=list(x);a[j%3]+=s
                options.append(((j,tuple(a)),t+1))
            for v,c in options:
                if c<=r and c<d.get(v,r+1):
                    d[v]=c;heapq.heappush(queue,(c,v))
    return d

@lru_cache(None)
def short(L,P):
    # For endpoints -1,0,1 a full tour plus at most one step suffices.
    d=dijkstra(L,P,L+3,False)
    return {(j,s):min(t for (k,m),t in d.items() if k==j and m&s==s)
            for j in ([-1,0,1] if not P else [0,1,3*P-1]) for s in range(8)}

def ball3(r):return (4*r**3+6*r*r+8*r+3)//3 if r>=0 else 0
@lru_cache(None)
def volume(r,L,P):
    # Positive and negative distances to lifted endpoints on the infinite line.
    D=L+2
    def cost(j):
        n,h=divmod(j,3)
        return abs(n*D+h)
    if P:
        endpoints=range(3*P)
        def dist(j):return min(cost(j),cost(j-3*P))
    else:
        endpoints=range(-3*(r//D+2),3*(r//D+2)+1)
        dist=cost
    V=0
    for j in endpoints:
        if j in (-1,0,1) or (P and j==3*P-1):
            for s in range(8):
                k=s.bit_count()
                rem=r-short(L,P)[j,s]
                if rem>=k:V+=(1<<k)*math.comb(rem,k)
        else:V+=ball3(r-dist(j))
    return V

def main():
    checks=0
    for L in [1,2,5,17]:
        for P in [0,1,2,8]:
            d=dijkstra(L,P,11,True)
            for r in range(12):
                assert sum(c<=r for c in d.values())==volume(r,L,P)
                checks+=1
    ans={'cross_checks':checks,'tables':[]}
    for L,P in [(1,1),(63,1),(1,0),(63,0),(1023,0),(63,64),(1,64)]:
        rows=[]
        for j in range(3,17):
            r=1<<j
            v=volume(r,L,P)
            rows.append(dict(r=r,volume=v,dimension=math.log2(volume(2*r,L,P)/v),
                             same_as_closed=v==volume(r,L,1)))
            if r<L:assert v==volume(r,L,1)
        print(L,P,[round(row['dimension'],4) for row in rows])
        ans['tables'].append(dict(seam=L,period=P or 'infinite',rows=rows))
    Path('results.json').write_text(json.dumps(ans,indent=2)+'\n')
if __name__=='__main__':main()
