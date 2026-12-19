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
if __name__=='__main__':
 d=load('samples.txt');ref=signal(d[320,80]);out={}
 for k in sorted(d):
    r=errors(signal(d[k]),ref);out[str(k)]=r;print(k,r['onset'],*[round(x,7) for x in r['last120']])
 Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
