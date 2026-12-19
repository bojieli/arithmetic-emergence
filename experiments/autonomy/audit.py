"""Independent direct readout and exact random-map null on four microscopic states."""
from itertools import product,combinations,permutations
from pathlib import Path
import json,math
def rule(f,x,y):
    # n=2, encode three inputs on each track in decreasing significance
    return ((f>>(4*(x%2)+2*(x//2)+y%2))&1)+2*((f>>(4*(x//2)+2*(x%2)+y//2))&1)
def ok(d,f,g):
    for x,y in product(range(4),repeat=2):
        a=rule(f,x,y)
        if d[a]!=d[x]^d[y] or d[rule(f,a,rule(g,x,y))]!=d[x]*d[y]:return False
    return True
codes=[bytes(v) for v in product(range(2),repeat=4) if 0<sum(v)<4]
found={(f,g,d.hex()) for f,g in product(range(256),repeat=2) for d in codes if ok(d,f,g)}
expected={(f,g,d) for f,g,d,t in json.loads(Path('local.json').read_text())[0]['solutions']}
assert found==expected
# Exact union by inclusion-exclusion, for each code set count compatible images for each row
pairs=list(product(range(4),repeat=2))
masks=[[sum(1<<j for j,(u,v) in enumerate(pairs) if (d[u],d[v])==(d[x]^d[y],d[x]|d[y])) for x,y in pairs] for d in codes]
def union(ids):
    def walk(ids,alive):
        total=0
        for j,k in enumerate(ids):
            new=[x&y for x,y in zip(alive,masks[k])]
            if all(new):
                total+=math.prod(x.bit_count() for x in new)-walk(ids[j+1:],new)
        return total
    return walk(ids,[65535]*16)
num=union(list(range(14)));bal=union([i for i,d in enumerate(codes) if sum(d)==2])
den=16**16
assert bal==6*4**16-12
parity={(f,g) for f,g,d in found if d=='00010100'}
def score(f,g):
    d=[0,1,1,0]
    return sum(d[rule(f,x,y)]==(d[x]^d[y]) and d[rule(f,rule(f,x,y),rule(g,x,y))]==d[x]*d[y] for x,y in pairs)
hist={}
for f,g in parity:
    for j in range(16):
        k=score(f^((1<<j)&255),g^((1<<j)>>8))
        hist[k]=hist.get(k,0)+1
assert 16 not in hist
out=dict(direct_success=len(found),parity_rules=len(parity),random_success=num,random_balanced=bal,total=den,probability=num/den,balanced_probability=bal/den,single_bit_hist=hist)
print(out)
Path('audit.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
