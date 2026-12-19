"""All local Boolean rules on two tracks. Each site sees both current bits and its left neighbor on track one."""
import json,itertools
from pathlib import Path
def run(n):
    N=1<<n
    def rule(f,x,y):
        return sum(((f>>(((x>>i&1)*4+(x>>((i-1)%n)&1)*2+(y>>i&1))))&1)<<i for i in range(n))
    tab=[bytes(rule(f,x,y) for x in range(N) for y in range(N)) for f in range(256)]
    def decoders(f):
        # equations phi(f(x,y))=phi(x) XOR phi(y), highest pivot elimination
        piv={}
        for x in range(N):
            for y in range(N):
                r=(1<<tab[f][x*N+y])^(1<<x)^(1<<y)
                while r:
                    j=r.bit_length()-1
                    if j not in piv:
                        piv[j]=r;break
                    r^=piv[j]
                if len(piv)==N:return
        free=sorted(set(range(N))-piv.keys())
        for t in range(1,1<<len(free)):
            a=sum((t>>j&1)<<b for j,b in enumerate(free))
            for j in sorted(piv):
                a|=((a&piv[j]).bit_count()%2)<<j
            yield bytes(a>>x&1 for x in range(N))
    add=[]; res=[];counts={}
    for f in range(256):
        for d in decoders(f):
            assert all(d[a]==d[i//N]^d[i%N] for i,a in enumerate(tab[f]))
            support=[i for i in range(n) if any(d[x]!=d[x^(1<<i)] for x in range(N))]
            add.append([f,d.hex()])
            # Second tick is product iff d(g(x,y))=d(x) OR d(y)
            target=bytes(a|b for a in d for b in d)
            for g in range(256):
                if all(d[v]==target[k] for k,v in enumerate(tab[g])):
                    assert all(d[tab[f][x*N+y]]==d[i//N]*d[i%N] for i,(x,y) in enumerate(zip(tab[f],tab[g])))
                    res.append([f,g,d.hex(),support])
                    counts[len(support)]=counts.get(len(support),0)+1
    return dict(n=n,add_rules=len(set(x[0] for x in add))*256,add_codes=len(add),pairs=len(set(tuple(x[:2]) for x in res)),support_counts=counts,solutions=res)
if __name__=='__main__':
    out=[run(n) for n in range(2,7)]
    Path('local.json').write_text(json.dumps(out,indent=2)+'\n')
    for x in out: print({k:v for k,v in x.items() if k!='solutions'},x['solutions'][:2])
