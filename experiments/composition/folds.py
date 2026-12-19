"""Exact arithmetic for a scan-line experiment. Standard Python 3.10+."""
from fractions import Fraction as Q
from itertools import pairwise, product
from pathlib import Path
import random, json
if not __debug__: raise RuntimeError("Assertions required")
rng=random.Random(463189)
H=Q(1,2)
def build(n):
    # Unequally-spaced alternating high/low extrema. Each leg has an extra kink.
    widths=[rng.randrange(11,101) for _ in range(n)]
    t=sum(widths)
    x=[Q(sum(widths[:j]),t) for j in range(n+1)]
    y=[Q(j%2) for j in range(n+1)]
    y2=[(1-Q(rng.randrange(30,451),1000) if v else Q(rng.randrange(30,451),1000)) for v in y]
    a=[(Q(0),y[0])]; b=[(Q(0),y2[0])]
    for j in range(n):
        r=Q(rng.randrange(20,81),100); s=Q(rng.randrange(20,81),100)
        for arr,z in [(a,y),(b,y2)]:
            arr.append((x[j]+r*(x[j+1]-x[j]),z[j]+s*(z[j+1]-z[j])))
            arr.append((x[j+1],z[j+1]))
    return tuple(a),tuple(b)
def hits(curve,h):
    # Distinct inputs whose output equals h. Endpoints counted once.
    result=set()
    for (x,y),(u,v) in pairwise(curve):
        assert x<u and y!=v
        if min(y,v)<=h<=max(y,v):
            result.add(x+(h-y)*(u-x)/(v-y))
    return result
def eval_map(curve,t):
    for (x,y),(u,v) in pairwise(curve):
        if x<=t<=u: return y+(t-x)*(v-y)/(u-x)
    raise ValueError(t)
def combine(f,g):
    # Full geometry of f after g, including every induced bend.
    points={x for x,y in g}
    for t,v in f[1:-1]:points.update(hits(g,t))
    return tuple((x,eval_map(f,eval_map(g,x))) for x in sorted(points))
def count(f):return len(hits(f,H))
def run():
    # Freeze detector and candidate laws before evaluating test devices.
    laws={'multiply':lambda a,b:a*b,'add':lambda a,b:a+b,'max':max,
          'outer':lambda a,b:a,'inner':lambda a,b:b,'absdiff':lambda a,b:abs(a-b)}
    raw=[]; results={}; pairs={}
    for phase,levels,repeats in [('pilot',[1,2,3],1),('test',[4,5,6,7,8],2)]:
        for m,n in product(levels,repeat=2):
            for rep in range(repeats):
                ff,gg=build(m),build(n)
                assert count(ff[0])==count(ff[1]) and count(gg[0])==count(gg[1])
                for i,j in product(range(2),repeat=2):
                    f,g=ff[i],gg[j]
                    a,b=count(f),count(g)
                    c=count(combine(f,g)); d=count(combine(g,f))
                    # Independent preimage-based validation, never used in forward construction
                    assert c==sum(len(hits(g,t)) for t in hits(f,H))
                    assert d==sum(len(hits(f,t)) for t in hits(g,H))
                    key=phase+'_'+('limited' if i else 'full')+'_'+('limited' if j else 'full')
                    r=results.setdefault(key,dict(N=0,order_changes=0,correct={k:0 for k in laws}))
                    r['N']+=1;r['order_changes']+=int(c!=d)
                    for k,test in laws.items():r['correct'][k]+=test(a,b)==c
                    raw.append(dict(setting=key,rep=rep,outer_read=a,inner_read=b,forward=c,reverse=d))
    f=((Q(0),Q(0)),(H,Q(1)),(Q(1),Q(0)))
    g=((Q(0),Q(3,10)),(H,Q(7,10)),(Q(1),Q(3,10)))
    witness=[count(f),count(g),count(combine(f,g)),count(combine(g,f))]
    assert witness==[2,2,0,4]
    for k,r in results.items():
        if k.endswith('_full'):assert r['correct']['multiply']==r['N']
    data=dict(seed=463189,counts=results,witness=witness,trials=raw)
    Path(__file__).with_name('folds.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(results,indent=1))
if __name__=='__main__':run()
