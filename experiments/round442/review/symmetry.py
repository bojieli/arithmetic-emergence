from itertools import product
V=list(product(range(5),repeat=4)) # x,y,z,w
o=V[0]
def adj(v):
    x,y,z,w=v
    return {((x+a)%5,(y+b)%5,(z+x*b)%5,(w+c)%5)
            for a,b,c in product(range(-1,2),repeat=3) if abs(a)+abs(b)+abs(c)==1}
G={v:adj(v) for v in V}
print('common neighbors among neighbors of identity')
for v in sorted(G[o]):
    print(v,sorted(len(G[v]&G[u]) for u in G[o]-{v}))
colors={v:i+1 for i,v in enumerate(sorted(G[o]|{o}))}
colors={v:colors.get(v,0) for v in V}
while True:
    labels={}
    def label(v):
        sig=colors[v],tuple(sorted(colors[u] for u in G[v]))
        return labels.setdefault(sig,len(labels))
    new={v:label(v) for v in V}
    print('colors',len(labels))
    if len(labels)==len(set(colors.values())):break
    colors=new
assert len(labels)==625
maps=[]
for a,b,c in product([-1,1],repeat=3):
    for swap in [False,True]:
        m={}
        for v in V:
            x,y,z,w=v
            if swap:x,y,z=y,x,x*y-z
            m[v]=(a*x%5,b*y%5,a*b*z%5,c*w%5)
        assert len(set(m.values()))==625 and all({m[u] for u in G[v]}==G[m[v]] for v in V)
        maps.append(m)
assert len({tuple(m.values()) for m in maps})==16
def inv(v):
    x,y,z,w=v
    return (-x%5,-y%5,(x*y-z)%5,-w%5)
for group in [[{v:v for v in V}],maps]:
    print('unordered pair orbits',len({min(m[u] for m in group for u in (v,inv(v))) for v in V}))
def cycles(path):
    if len(path)==5:
        if o in G[path[-1]]:yield path
        return
    for v in G[path[-1]]-set(path):yield from cycles(path+[v])
pairs={tuple(sorted([p[1],p[-1]])) for p in cycles([o])}
print('five-cycle neighbor pairs',sorted(pairs))
assert len(pairs)==3 and len(set(sum(pairs,())))==6
