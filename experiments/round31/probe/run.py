"""Distance twins on 2048 vertices. Standard library only."""
from collections import deque,Counter
from itertools import product
from pathlib import Path
import json,random
Q,M=16,8
N=Q*Q*M
def idx(x,y,z):return (x%Q*Q+y%Q)*M+z%M
A=[[idx(x+1,y,z),idx(x-1,y,z),idx(x,y+1,z+x),idx(x,y-1,z-x)]
   for x,y,z in product(range(Q),range(Q),range(M))]
B=[v[:] for v in A]
for i,j,k in [(0,8,384),(8,0,395),(384,395,0),(395,384,8)]:
    B[i].remove(j)
    B[i].append(k)
def bfs(adj,s):
    d=[-1]*N
    count=[0]*N
    count[s]=1
    d[s]=0
    todo=deque([s])
    while todo:
        i=todo.popleft()
        e=d[i]+1
        for j in adj[i]:
            if d[j]<0:
                d[j]=e
                todo.append(j)
            if d[j]==e:count[j]+=count[i]
    return d,count
def rows():
    return {s:(x,a,b) for s in range(N) for x,a in [bfs(A,s)] for y,b in [bfs(B,s)] if x==y}
def walks(G,u,v,T):
    y=[0]*N
    y[u],y[v]=1,-1
    w=[y]
    for _ in range(T):
        y=[y[a]+y[b]+y[c]+y[d] for a,b,c,d in G]
        w.append(y)
    return w

def moments(r,T=64):
    P,Q=[walks(A,*e,T) for e in [(0,395),(384,8)]]
    U,V=[walks(B,*e,T) for e in [(0,395),(384,8)]]
    def first(s):
        trace=next((t+1 for t in range(T) if P[t][s] or Q[t][s]),None)
        for t in range(2,T+1,2):
            value=sum(P[i][s]*V[t-i-1][s]+Q[i][s]*U[t-i-1][s] for i in range(t))
            if value:return trace,t,value
        return trace,None,None
    return {s:first(s) for s in r}
def wave(G,u,v,T):
    y=[0]*N
    y[u]=1
    if v is not None:y[v]=-1
    old=[0]*N
    w=[y]
    for _ in range(T):
        old,y=y,[4*y[i]+y[a]+y[b]+y[c]+y[d]-16*old[i] for i,(a,b,c,d) in enumerate(G)]
        w.append(y)
    return w

def differences(r,T):
    P,Q=[wave(A,*e,T) for e in [(0,395),(384,8)]]
    U,V=[wave(B,*e,T) for e in [(0,395),(384,8)]]
    return {s:[sum(P[i][s]*V[t-i-1][s]+Q[i][s]*U[t-i-1][s] for i in range(t)) for t in range(T+1)] for s in r}
def equal_returns():
    # Two directly verified six-regular graphs with identical local resolvent.
    from itertools import combinations
    out={}
    for name,diffs in [('rook',[(i,0) for i in (1,2,3)]+[(0,i) for i in (1,2,3)]),
        ('diagonal',[(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1)])]:
        G=[{(x+a)%4*4+(y+b)%4 for a,b in diffs} for x,y in product(range(4),repeat=2)]
        assert all(len(G[i]&G[j])==(6 if i==j else 2) for i,j in product(range(16),repeat=2))
        out[name]=sum(all(j in G[i] for i,j in combinations(C,2)) for C in combinations(range(16),4))
    assert out==dict(rook=8,diagonal=0)
    return out

def main():
    from math import erfc,sqrt
    r=rows()
    assert len(r)==654
    T=64
    m=moments(r,T)
    W=differences(range(N),T)
    assert all(next((i,v) for i,v in enumerate(W[s]) if v)==(t,val) for s,(_,t,val) in m.items())
    baseline=[v[0] for v in wave(A,0,None,T)]
    for s in [0,1,22,1217,1855,2047]:
        assert [x[s] for x in wave(A,s,None,T)]==baseline
        assert [x[s]-z for x,z in zip(wave(B,s,None,T),baseline)]==W[s]
    def first(sources):
        return next((t for t in range(T+1) if all(W[s][t] for s in sources)),None)
    t0=first(r)
    train=[s for s in r if (s//8)%16<8]
    test=[s for s in r if s not in train]
    def weakest(ids,t):return min(abs(W[s][t]) for s in ids)/4**t
    chosen=max(range(T+1),key=lambda t:weakest(train,t))
    def score(t):
        row=dict(t=t,reference=baseline[t]/4**t,min_train=weakest(train,t),min_test=weakest(test,t),
                 min_overall=weakest(range(N),t),test_equal=sum(W[s][t]==0 for s in test),noise=[])
        for sigma in (1e-7,1e-6,1e-5,1e-4,1e-3):
            def tail(x):return .5*erfc(x/sqrt(2))
            fp=2*tail(3)
            tp=sum(tail(3-W[s][t]/4**t/sigma)+tail(3+W[s][t]/4**t/sigma) for s in test)/len(test)
            row['noise'].append(dict(sigma=sigma,fp=fp,tp=tp,balanced=(1-fp+tp)/2))
        return row
    def counts(ids):
        return dict(n=len(ids),distance_identical=len(ids),
           distinguish_by_count=sum(r[s][1]!=r[s][2] for s in ids),
           distinguish_by_0_8=sum(any(r[s][1][j]!=r[s][2][j] for j in (0,8)) for s in ids),
           first_wave_difference=dict(sorted(Counter(m[s][0] for s in ids).items())),
           first_local_difference=dict(sorted(Counter(m[s][1] for s in ids).items())))
    control={s:dict(distance=r[s][0][0],count_a=r[s][1][0],count_b=r[s][2][0],first_elsewhere=m[s][0],first_local=m[s][1],integer_gap=m[s][2]) for s in [1,22,1217]}
    out=dict(negative_control_cliques=equal_returns(),sources=counts(r),train=counts(train),test=counts(test),control=control,
        earliest_universal=score(t0),earliest_anywhere=first(range(N)),training_choice=score(chosen),
        single_max=max(sum(a[j]!=b[j] for d,a,b in r.values()) for j in range(N)),
        signals_on_restricted_receivers=sum(any(a[j]!=b[j] for j in r) for d,a,b in r.values()))
    Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
