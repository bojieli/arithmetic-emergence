import frame,math,random,json
from pathlib import Path
def world(seed,kind='linear'):
    base,_=frame.build(10,5,seed,kind)
    ids=list(range(len(base)*9));random.Random(seed+11).shuffle(ids)
    G=[None]*len(ids)
    for i,row in enumerate(base):
        for w in range(9):
            G[ids[i*9+w]]=[ids[9*j+w] for j in row]+[ids[9*i+(w+s)%9] for s in (-1,1)]
    return G
def correction(x):return x*(x*x-1)*(x*x-.25)/(1+x**6)
def oracle(G,alt=0):
    def measure(u,v):
        return [2*x-v[i]+.04*(sum(u[j] for j in G[i])-7*x+(.1*x*math.log(x*x) if x else 0))+alt*correction(x) for i,x in enumerate(u)]
    return measure
def train(n,ask,seed):
    rng=random.Random(seed);zero=[0]*n
    def impulse(x):
        t=zero.copy();t[0]=x
        return t
    a=ask(impulse(1),zero)
    b=ask(impulse(.5),zero)
    c=ask(zero,impulse(1))
    p=(a[0],(2*b[0]-a[0])/math.log(.25),max(a[1:]),c[0])
    # Exclude candidates activated when all true neighbors are silent
    masks=[(1<<n)-1-(1<<i) for i in range(n)]
    checkpoints={}
    for t in range(1,421):
        u=[int(rng.randrange(7)==0) for i in range(n)]
        out=ask(u,zero)
        off=~sum(1<<i for i,x in enumerate(u) if x)
        for i,x in enumerate(out):
            if x-p[0]*u[i]<.5*p[2]:masks[i]&=off
        if t in (60,120,180,240,300,360,420):
            checkpoints[t]=sum(i.bit_count() for i in masks)
    G=[]
    for z in masks:
        row=[]
        while z:
            row.append((z&-z).bit_length()-1);z&=z-1
        G.append(row)
    return G,p,checkpoints
def read(G):
    # W participates in four commuting squares, X and Y in two
    layer={}
    for i,row in enumerate(G):
        counts={j:sum(len(set(G[j])&set(G[k]))-1 for k in row if k!=j) for j in row}
        lo,hi=min(counts.values()),max(counts.values())
        if lo==hi:raise frame.Failure('tie')
        layer[i]=[j for j in row if counts[j]==lo]
    seen={0};q=[0]
    for i in q:
        for j in layer[i]:
            if j not in seen:seen.add(j);q.append(j)
    index={j:i for i,j in enumerate(q)}
    L,_=frame.reconstruct([[index[j] for j in layer[i]] for i in q])
    C,word,_=frame.discover(L);_,period=frame.inspect(L)
    return q,L,C,period,word
def score(G,p,ask):
    a,b,d,c=p[:4];extra=p[4] if len(p)>4 else 0;n=len(G)
    def predict(u,v):
        return [a*x+(b*x*math.log(x*x) if x else 0)+d*sum(u[j] for j in G[i])+c*v[i]+extra*correction(x) for i,x in enumerate(u)]
    q,L,C,period,word=read(G)
    good=0
    for h in range(1,13):
        for k in range(1,13):
            i=(h*167+k*73)%len(q);j=i
            for _ in range(h*k%period):j=C[j]
            good+=j==frame.walk(L,i,[1]*h+[2]*k+[-1]*h+[-2]*k)
    rng=random.Random(991)
    tests=[]
    for init in ([0.]*37+[1.]+[0.]*(n-38),[rng.uniform(-.75,.75) for _ in range(n)]):
        prev=[0.]*n;u=init;v=prev;y=init
        errors=[]
        for t in range(24):
            u,prev=ask(u,prev),u;y,v=predict(y,v),y
            errors.append(math.sqrt(sum((x-z)**2 for x,z in zip(u,y))/n))
        tests.append(errors)
    return dict(layer=len(q),word=word,p=period,products=good,errors=tests)
def geometry(G,p,ask):
    q,L,C,period,_=read(G)
    # Coordinate origin, signed axes and W sign are arbitrary.
    def order(k):
        i=L[0][k];n=1
        while i:i=L[i][k];n+=1
        return n
    m=order(1);assert m==order(2)
    plane=set(q);stacks=[]
    for a in q:
        stack=[a];v=min(set(G[a])-plane)
        while v!=a:
            stack.append(v)
            candidates=[j for j in G[v] if j!=stack[-2] and not any(k in G[stack[-2]] for k in G[j] if k!=v)]
            assert len(candidates)==1
            v=candidates[0]
        stacks.append(stack)
    # propagate a single W orientation by requiring cross-layer adjacency
    seen={0};todo=[0]
    for i in todo:
        for j in L[i].values():
            if j not in seen:
                if stacks[j][1] not in G[stacks[i][1]]:stacks[j][1:]=stacks[j][:0:-1]
                seen.add(j);todo.append(j)
    size=len(stacks[0]);ids={}
    for x in range(m):
        for y in range(m):
            j=frame.walk(L,0,[2]*y+[1]*x)
            for z in range(period):
                for w,v in enumerate(stacks[j]):ids[x,y,z,w]=v
                j=C[j]
    assert len(set(ids.values()))==len(G)
    def make(twist):
        g=[None]*len(G)
        for (x,y,z,w),i in ids.items():
            g[i]=[ids[(x+s)%m,y,z,w] for s in [-1,1]]+[ids[x,(y+s)%m,(z+s*twist*x)%period,w] for s in [-1,1]]+[ids[x,y,z,(w+s)%size] for s in [-1,1]]
        return g
    original=make(1);flat=make(0)
    assert all(sorted(r)==g for r,g in zip(original,G))
    def errors(graph,start):
        a,b,d,c=p;u=y=start;prev=v=[0.]*len(u);out=[]
        for t in range(24):
            new=[a*x+(b*x*math.log(x*x) if x else 0)+d*sum(y[j] for j in graph[i])+c*v[i] for i,x in enumerate(y)]
            u,prev=ask(u,prev),u;y,v=new,y
            out.append(math.sqrt(sum((l-r)**2 for l,r in zip(u,y))/sum(l*l for l in u)))
        return out
    out={}
    for tag in ['single','uniform']:
        start=[0.]*len(G)
        for z in range(period if tag=='uniform' else 1):start[ids[1,1,z,1]]=1.
        out[tag]=dict(full=errors(original,start),flat=errors(flat,start))
    return out

rows=[]
for seed in (13,211,752):
    G=world(seed);n=len(G);truth=oracle(G);other=oracle(G,.003)
    def measure(u,v):
        x=truth(u,v)
        assert x==other(u,v)
        return x
    fit,p,c=train(n,measure,seed*3)
    assert all(sorted(t)==f for t,f in zip(G,fit))
    row=dict(seed=seed,links=c,coef=p,ordinary=score(fit,p,truth),alternative=score(fit,p,other))
    assert row['ordinary']['products']==144
    u=[.75]+[0.]*(n-1)
    e=(other(u,[0.]*n)[0]-.75*(p[0]+p[1]*math.log(.75**2)))/correction(.75)
    row['extra']=e;row['repaired']=score(fit,p+(e,),other)
    row['geometry']=geometry(fit,p,truth)
    rows.append(row)
    print(c,p,[[z[-1] for z in row[k]['errors']] for k in ['ordinary','alternative']],flush=True)
Path('results.json').write_text(json.dumps(rows,indent=2)+'\n')
