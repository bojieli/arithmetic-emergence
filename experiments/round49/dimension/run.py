from math import log2
from pathlib import Path
import hashlib,tempfile,subprocess,os,json,statistics
root=Path(__file__).resolve().parent
if (root/'preregistration.md').exists():
    assert hashlib.sha256((root/'preregistration.md').read_bytes()).hexdigest()=='749764d0d181447fd59e4f0ecce95906726acf1d38f752341b4b9a98f324049f'
def volumes(m=1024):
    o=(0,0,0);seen={o};front=seen.copy();b=[1]
    for t in range(32):
        nxt=set()
        for x,y,z in front:
            for k in [1,-1]:
                nxt.update([((x+k)%m,y,z),(x,(y+k)%m,(z+x*k)%5)])
        front=nxt-seen;seen.update(front);b.append(len(seen))
    return b
B=volumes()
B2=volumes(1025)
def stats(shell,n,base=B):
    v=[sum(shell[i]*base[r-i] for i in range(r+1))/12 for r in (8,16,32)]
    a,b=log2(v[1]/v[0]),log2(v[2]/v[1])
    share=sum(shell)/(12*n)
    return dict(volumes=v,d1=a,d2=b,coverage=share,passed=2.8<=a<=3.2 and 2.8<=b<=3.2 and share<.8)
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'graphs'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',root/'graph.cpp','-o',exe],check=True)
    lines=subprocess.check_output([exe],text=True).splitlines()
rows=[]
for line in lines:
    data=list(map(int,line.split()))
    assert len(data)==75
    n,seed,init,rule=data[:4]
    start,end,valid,accept,flat=data[37:42]
    rows.append(dict(N=n,seed=seed,init=init,rule=rule,start=start,end=end,valid=valid,accepted=accept,ties=flat,coherent_before=stats(data[4:37],n,B2),coherent_after=stats(data[42:],n,B2),before=stats(data[4:37],n),after=stats(data[42:],n)))
def summarize(r,i,prefix=""):
    tests=[v for v in rows if v['rule']==r and v['init']==i and v['N']==16384]
    assert len(tests)==6
    med=statistics.median
    out=dict(rule=r,init=i,passed=sum(v[prefix+'after']['passed'] for v in tests),
             initial_pass=sum(v[prefix+'before']['passed'] for v in tests),
             accepted=med(v['accepted'] for v in tests),score=med(v['end']/v['N'] for v in tests))
    for k in ['d1','d2','coverage']:
        out[k]=med(v[prefix+'after'][k] for v in tests)
        out['before_'+k]=med(v[prefix+'before'][k] for v in tests)
    print(out);return out
summary=[summarize(r,i) for r in range(3) for i in range(3)]
coherent_summary=[summarize(r,i,"coherent_") for r in range(3) for i in range(3)]
assert len(rows)==81
def exhaustive(n,stride):
    # By rotation set first source to 0. Enumerate four-cycles by paths.
    from collections import Counter
    out=Counter()
    def adj(i):
        return {(i+t)%n for t in [1,-1,stride,-stride]}
    for c in range(1,n):
        a,b,d=0,stride,(c+stride)%n
        if a==d or b==c or d in adj(a) or b in adj(c):continue
        G={j:adj(j) for j in (a,b,c,d)}
        def score(i,j):
            nx=G[i]-{j};ny=G[j]-{i}
            return len(nx&ny),sum(len((G[x] if x in G else adj(x))&ny) for x in nx)
        t=sq=0
        for i,j,sign in [(a,b,-1),(c,d,-1),(a,d,1),(c,b,1)]:
            G[i].discard(j);G[j].discard(i)
            h,u=score(i,j)
            t+=sign*h;sq+=sign*u
            if sign==1:
                G[i].add(j);G[j].add(i)
        out[(t,sq)]+=1
    hist=dict(stride=stride,N=n,changes=[[a,b,h] for (a,b),h in sorted(out.items())],best_tri=max(k[0] for k in out),best_sq=max(k[1] for k in out))
    print(hist)
    return hist
scan=[exhaustive(s*s,b) for s in (64,128) for b in (2,s)]
Path(__file__).with_name('results.json').write_text(json.dumps(dict(exhaustive=scan,summary=summary,runs=rows,xy=B,xy_coherent=B2,coherent_summary=coherent_summary),indent=2)+'\n')
