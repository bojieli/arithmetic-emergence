from pathlib import Path
import gzip,math,json
data={}
with gzip.open('samples.txt.gz','rt') as f:
    for l in f:
        m,n,b,s,k,t,*x=l.split()
        key=tuple(map(int,[m,n,b,s]))
        r=data.setdefault(key,[[],[],[],[]])[int(k)]
        assert len(r)==int(t)
        r.append(list(map(float,x)))
assert len(data)==80
def combined(v):
    assert all(len(z)==1801 for z in v)
    return [[q-a-b+o for o,a,b,q in zip(*z)] for z in zip(*v)]
out=[]
for key in sorted(data):
    m,n,b,s=key
    ref=combined(data[320,321,b,s]);test=combined(data[key])
    vals=[]
    for t in (240,480,840,1440,1800):
        a=ref[t-59:t+1];d=test[t-59:t+1]
        er=math.sqrt(sum((x-y)**2 for u,v in zip(a,d) for x,y in zip(u,v))/sum(x*x for u in a for x in u))
        vals.append(er)
    out.append(dict(key=key,errors=vals))
for m in (80,160,240):
    for loc in [(m,m+1),(m,321),(320,m+1)]:
        x=[r['errors'] for r in out if r['key'][:2]==loc]
        print(loc,[sum(v>.01 for v in col) for col in zip(*x)],['%.4g'%max(col) for col in zip(*x)])
Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
