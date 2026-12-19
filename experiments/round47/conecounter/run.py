from pathlib import Path
import json,math,hashlib
raw=Path('samples.txt').read_bytes();d={}
for line in raw.splitlines():
    if b"MiB" in line:continue
    p,k,t,*obs=line.split();c=1
    p,c,k,t=map(int,(p,c,k,t))
    x=list(map(float,obs));assert len(x)==4*p and all(map(math.isfinite,x))
    v=d.setdefault((p,c),[[],[],[]])[k-1]
    assert t==len(v)
    v.append(x)
def mixed(p):
    a,b,c=d[p,1]
    return [[math.fsum(row[i*p:(i+1)*p]) for i in range(4)] for row in ([z-x-y for x,y,z in zip(*vs)] for vs in zip(a,b,c))]
def delta(a,b,T):
    def norm(w):return sum(t*t for v in w[:T+1] for t in v)
    return math.sqrt(norm([[x-y for x,y in zip(u,v)] for u,v in zip(a,b)])/norm(b))
out=[]
for p in [10,20,40,80]:
    assert all(len(x)==641 for x in d[p,1])
    a=mixed(p);b=mixed(80)
    row=dict(p=p,relative=[delta(a,b,t) for t in (20,40,80,120,180,240,360,480,640)],onset=next((t for t in range(241) if max(abs(x-y) for x,y in zip(a[t],b[t]))>1e-8),None))
    out.append(row);print(row)
Path('results.json').write_text(json.dumps(dict(sha256=hashlib.sha256(raw).hexdigest(),rows=out),indent=2)+'\n')
