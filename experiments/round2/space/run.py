"""Directed dependencies only. Seeded independent damaged graphs. Python 3.10+."""
import itertools,random,json,math,statistics,pathlib
from collections import defaultdict
def geometry(q):
    coords=list(itertools.product(range(q),repeat=3));index={x:i for i,x in enumerate(coords)}
    return [{index[(a%q,b%q,c%q)] for a,b,c in [(x+1,y,z),(x-1,y,z),(x,y+1,z+x),(x,y-1,z-x)]} for x,y,z in coords]
def recover(E):
    pred=defaultdict(set)
    for a,bs in E.items():
        for b in bs:pred[b].add(a)
    same={};guess={}
    for a,bs in E.items():
        scores={b:sum(len(bs&E[c])-1 for c in pred[b] if c!=a) for b in bs}
        cert=[b for b in bs if scores[b]>=2]
        if len(cert)==1:same[a]=cert[0]
        best=max(scores.values(),default=-1)
        win=[b for b in bs if scores[b]==best]
        if len(win)==1:guess[a]=win[0]
    def infer(m):
        return {(min(a,c),max(a,c)) for a,b in m.items() for c in pred[b] if c!=a}
    return set(same.items()),infer(same),set(guess.items()),infer(guess)
def exact(p,s):
    # p=link survival, s=event survival. Spatial target is a source-slice pair.
    t=s*s*p**3
    def prob(k,n=3):
        return sum(math.comb(n,j)*t**j*(1-t)**(n-j) for j in range(k,n+1))
    links=0.
    for A,B,X,Y in itertools.product([0,1],repeat=4):
        # condition on both sources present. A,B are same-site edges including target survival.
        # X,Y are cross edges into those targets; their coin tosses apply only when target present.
        w=(s*p)**(A+B)*(1-s*p)**(2-A-B)*p**(X+Y)*(1-p)**(2-X-Y)
        h=prob(2-A*B*X*Y)
        links+=w*(1-(1-A*X*h)*(1-B*Y*h))
    return [s*s*p*prob(2,4),s*s*links]
def trial(G,K,p,s,mode,rng):
    n=len(G);ids=rng.sample(range(n*K*20),n*K)
    E={u:set() for u in ids if rng.random()<s}
    same=set();pairs=set()
    for t in range(K-1):
        for i,nb in enumerate(G):
            a=ids[n*t+i];b=ids[n*(t+1)+i];same.add((a,b))
            for j in nb:
                c=ids[n*t+j];pairs.add((min(a,c),max(a,c)))
            if a not in E:continue
            for j in sorted(nb|{i}):
                d=ids[n*(t+1)+j]
                if mode=='no_self' and j==i:continue
                if d in E and rng.random()<p:E[a].add(d)
            if mode=='insertion' and rng.random()<.25:
                j=rng.randrange(n)
                if j not in nb|{i}:E[a].add(ids[n*(t+1)+j])
    m,g,b,l=recover(E)
    return [len(m&same)/len(same),len(g&pairs)/len(pairs),len(m-same),len(g-pairs),len(b&same)/len(same),len(l&pairs)/len(pairs),len(b-same),len(l-pairs)]
def main():
    rs=random.Random(31872);out=[]
    for q in (5,7,9):
        G=geometry(q)
        z=trial(G,10,1,1,'clean',rs)
        assert z==[1,1,0,0,1,1,0,0]
    assert recover({x:set(range(10,20)) for x in range(10)})==(set(),set(),set(),set())
    G=geometry(5)
    for p,s,mode in [(1,1,'clean'),(.95,1,'link'),(.9,1,'link'),(.8,1,'link'),(.6,1,'link'),(1,.9,'event'),(.9,.9,'both'),(1,1,'no_self'),(.9,1,'insertion')]:
        trials=1 if mode=='clean' else 80
        v=list(zip(*(trial(G,6,p,s,mode,rs) for _ in range(trials))))
        theory=exact(p,s) if mode not in ['no_self','insertion'] else None
        row=dict(mode=mode,p=p,s=s,trials=trials,theory=theory)
        for k,vals in zip(['same','space','same_false','space_false','guess_same','guess_space','guess_same_false','guess_space_false'],v):
            row[k]=dict(mean=statistics.mean(vals),se=(statistics.stdev(vals)/math.sqrt(trials) if trials>1 else None),total=sum(vals) if 'false' in k else None)
        if theory:
            assert not sum(v[2]+v[3])
            for k,t in zip(('same','space'),theory):
                assert abs(row[k]['mean']-t)<=6*(row[k]['se'] or 0)+1e-10
        if mode=='no_self':assert not sum(v[0]+v[1])
        if mode=='insertion':assert sum(v[3])>0
        print(mode,p,s,[round(statistics.mean(x),5) for x in v],theory)
        out.append(row)
    pathlib.Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
