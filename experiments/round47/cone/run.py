import json,math,hashlib
from pathlib import Path
def load(file):
    d={}
    for l in Path(file).read_bytes().splitlines():
        m,p,k,t,*a=l.split()
        z=d.setdefault((int(m),int(p)),[[],[],[]])[int(k)-1]
        assert int(t)==len(z)
        z.append(list(map(float,a)))
    return d
def signal(rows):
    a,b,c=rows
    assert len(a)==len(b)==len(c)==1441
    return [[z[j]-x[j]-y[j] for j in range(1,12,3)] for x,y,z in zip(a,b,c)]
def errors(x,y):
    def rel(i,t):
        return math.sqrt(sum((a-b)**2 for u,v in zip(x[i:t+1],y[i:t+1]) for a,b in zip(u,v))/sum(b*b for v in y[i:t+1] for b in v))
    ts=(120,240,480,720,960,1200,1440)
    return dict(ticks=ts,cumulative=[rel(0,t) for t in ts],last120=[rel(t-119,t) for t in ts],onset=next((i for i in range(1441) if max(abs(a-b) for a,b in zip(x[i],y[i]))>1e-8),None))
def records():
    d=[[],[],[]]
    for row in Path('samples.txt').read_bytes().splitlines():
        k,t,*x=row.split();r=d[int(k)-1]
        assert int(t)==len(r)
        x=list(map(float,x))
        r.append([z for i in range(0,20,5) for z in (x[i],sum(x[i:i+5]),sum(u*u for u in x[i:i+5]))])
    return d
if __name__=='__main__':
    truth=records();ref=signal(truth)
    out={}
    for k,v in sorted(load('../duration/samples.txt').items()):
        r=errors(signal(v),ref);out[str(k)]=r;print(k,r['onset'],*[f'{x:.3g}' for x in r['last120']])
    Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
