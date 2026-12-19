import math,random,subprocess,tempfile,json
from pathlib import Path
def detect(x,y,guard):
    phase=y[32]/abs(y[32])
    masked=[k for k in range(1,33) if abs(x[k+32])>.03]
    if guard and len(masked)!=2:return 0
    def score(k):
        if k in masked:return 0
        return abs(y[k+32]/phase-(y[32-k]/phase).conjugate())
    k=max(range(1,33),key=score)
    return k if score(k)>6e-6 else 0
def run(ratio):
    rng=random.Random(981744)
    out=[]
    for rep in range(8):
        inp=''.join(f'{rng.random()*math.tau} {rng.random()*math.tau} {ratio}\n' for j in range(120))
        raw=subprocess.check_output([exe,'192','32','1','.1','.1','1'],input=inp,text=True)
        for line in raw.splitlines():
            a,b,i,j,t,*u=map(float,line.split())
            v=[complex(x+rng.gauss(0,1e-6),y+rng.gauss(0,1e-6)) for x,y in zip(u[::2],u[1::2])]
            if t==0:start=v
            elif b>8:out.append((int(a+b),detect(start,v,False),detect(start,v,True)))
    assert len(out)==736
    return dict(ratio=ratio,N=len(out),correct=sum(t==p for t,p,q in out) if ratio else None,abstain=sum(p==0 for t,p,q in out),guarded_abstain=sum(q==0 for t,p,q in out),doubled_first=sum(p==2*a for (t,p,q),a in zip(out,[a for _ in range(8) for a in range(1,17) for b in range(a+1,17) if b>8])))
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'field'
    subprocess.run(['c++','-std=c++17','-O3','field.cpp','-o',exe],check=True)
    rows=[run(x) for x in (1,.7,1.3,.4,0)]
print(rows)
Path('results.json').write_text(json.dumps(rows,indent=2)+'\n')
