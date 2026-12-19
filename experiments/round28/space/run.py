"""Timing-only inversion on a periodic Heisenberg graph. Python standard library."""
from itertools import product
from collections import deque
from pathlib import Path
import random,json
Q,M,T=16,8,18
sites=list(product(range(Q),range(Q),range(M)))
N=len(sites)

def idx(x,y,z):return (x%Q*Q+y%Q)*M+z%M
def relative(a,b):
    x,y,z=a
    u,v,w=b
    return idx(u-x,v-y,w-z-x*(v-y))
def graph():
    return [[idx(x+1,y,z),idx(x-1,y,z),idx(x,y+1,z+x),idx(x,y-1,z-x)] for x,y,z in sites]
def bfs(adj,s):
    d=[-1]*len(adj)
    d[s]=0
    todo=deque([s])
    while todo:
        i=todo.popleft()
        for j in adj[i]:
            if d[j]==-1:
                d[j]=d[i]+1
                todo.append(j)
    return d

def timings():
    # Cover all three doubled periods. Signs project the eight lifts.
    def lift(x,y,z):return (x%(2*Q)*(2*Q)+y%(2*Q))*(2*M)+z%(2*M)
    adj=[(lift(x+1,y,z),lift(x-1,y,z),lift(x,y+1,z+x),lift(x,y-1,z-x))
        for x,y,z in product(range(2*Q),range(2*Q),range(2*M))]
    bits=list(product((0,1),repeat=3))
    lifts=[[lift(x+a*Q,y+b*Q,z+c*M) for a,b,c in bits] for x,y,z in sites]
    old=[0]*len(adj)
    u=[1]+[0]*(len(adj)-1)
    first=[[T+1]*N for _ in bits]
    for t in range(T+1):
        for j,ls in enumerate(lifts):
            a,b,c,d,e,f,g,h=(u[i] for i in ls)
            if not (a or b or c or d or e or f or g or h):continue
            for k,v in enumerate((a+b+c+d+e+f+g+h,a-b+c-d+e-f+g-h,
                    a+b-c-d+e+f-g-h,a-b-c+d+e-f-g+h,a+b+c+d-e-f-g-h,a-b+c-d-e+f-g+h,
                    a+b-c-d-e-f+g+h,a-b-c+d-e+f+g-h)):
                if v and first[k][j]>T:first[k][j]=t
        old,u=u,[4*u[j]+u[a]+u[b]+u[c]+u[d]-16*old[j] for j,(a,b,c,d) in enumerate(adj)]
    return first
def invert(records):
    # Every surviving edge is compatible with the observed distance gradients.
    allbits=(1<<N)-1
    keep=[allbits^(1<<j) for j in range(N)]
    for record in records:
        masks=[0]*(T+3)
        for j,t in enumerate(record):masks[t]|=1<<j
        allowed=[masks[t-1]|masks[t+1]|masks[T+1] for t in range(T+1)]+[allbits]
        keep=[m&allowed[t] for m,t in zip(keep,record)]
    return keep

def prune(keep,rows):
    # The graph is regular. Each finite nonzero shell needs a predecessor.
    deg=rows[0].count(1)
    forced=[0]*N
    while True:
        for i,m in enumerate(keep):
            if m.bit_count()==deg:forced[i]=m
        for row in rows:
            masks=[0]*(T+2)
            for j,t in enumerate(row):masks[t]|=1<<j
            for i,t in enumerate(row):
                if not 0<t<=T:continue
                option=keep[i]&(masks[t-1]|masks[T+1])
                if option.bit_count()==1:
                    forced[i]|=option
        for i,m in enumerate(forced):
            while m:
                b=m&-m
                forced[b.bit_length()-1]|=1<<i
                m-=b
        changed=False
        for i,m in enumerate(forced):
            assert m.bit_count()<=deg and m&keep[i]==m
            if m.bit_count()!=deg or keep[i]==m:continue
            z=keep[i]^m
            while z:
                b=z&-z
                keep[b.bit_length()-1]^=1<<i
                z-=b
            keep[i]=m
            changed=True
        if not changed:return

def score(rows,truth,reference,queries,regular=False):
    keep=invert(rows)
    if regular:prune(keep,rows)
    adj=[]
    for bits in keep:
        ns=[]
        while bits:
            b=bits&-bits
            ns.append(b.bit_length()-1)
            bits-=b
        adj.append(ns)
    nt=sum(len(v) for v in adj)//2
    tp=sum(j in adj[i] for i,ns in enumerate(truth) for j in ns)//2
    errors=[]
    for src,ds in reference:
        pred=bfs(adj,src)
        errors.extend(None if pred[j]<0 else pred[j]-ds[j] for j in queries)
    return dict(probes=len(rows),edges=nt,true_edges=tp,precision=tp/nt if nt else None,
                recall=tp/(2*N),pairs=len(errors),exact=errors.count(0),disconnected=errors.count(None),
                shorter=sum(x is not None and x<0 for x in errors),
                longer=sum(x is not None and x>0 for x in errors))

def main():
    first=timings()
    base=graph()
    d=bfs(base,0)
    assert first[0]==d
    results={}
    for name,ks in [('central',[1]),('horizontal',[2,4]),('three',[1,2,4]),('seven',range(1,8))]:
        arrivals=[min(first[k][i] for k in ks) for i in range(N)]
        results[name]=dict(missing=arrivals.count(T+1),late=sum(v<=T and v!=w for v,w in zip(arrivals,d)))
    assert results['three']==dict(missing=8,late=0)
    assert [min(first[2][i],first[4][i]) for i in range(N)]==[min(first[1][i],first[2][i],first[4][i]) for i in range(N)]
    out=dict(profiles=results,seeds=[])
    for seed in [279,927,1055]:
        ids=list(range(N))
        random.Random(seed).shuffle(ids)
        inv={v:j for j,v in enumerate(ids)}
        truth=[[inv[j] for j in base[i]] for i in ids]
        reference=[(s,bfs(truth,s)) for s in range(128,160)]
        queries=range(160,N)
        relative_ids=[[relative(sites[i],sites[j]) for j in ids] for i in ids[:128]]
        trial=dict(seed=seed)
        for name,ks in [('central',[1]),('three',[1,2,4])]:
            arrival=[min(first[k][i] for k in ks) for i in range(N)]
            rows=[[arrival[j] for j in ls] for ls in relative_ids]
            trial[name]=[score(rows[:n],truth,reference,queries) for n in [8,16,32,64,128]]
        trial["regular"]=[score(rows[:n],truth,reference,queries,True) for n in [16,32,64,128]]
        # Swapping non-source labels with identical raw timing signatures
        # preserves the observations and may alter adjacency for another pair.
        for count in (4,8,16):
            sig={}
            swaps=0
            example=None
            for j in range(count,N):
                key=tuple(first[k][row[j]] for row in relative_ids[:count] for k in (1,2,4))
                if key in sig:
                    i=sig[key]
                    for a in truth[i]:
                        if a>=count and a!=j and a not in truth[j]:
                            swaps+=1
                            if example is None:example=(i,j,a,bfs(truth,j)[a])
                            break
                sig[key]=j
            trial['swap_'+str(count)]=dict(witnesses=swaps,example=example)
        out['seeds'].append(trial)
    assert all(r['regular'][-1]['edges']==r['regular'][-1]['true_edges']==2*N for r in out['seeds'])
    Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
