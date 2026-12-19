"""Analyze recorded double precision GPU histories, with independent CPU replay."""
import math,json,hashlib
from pathlib import Path
data=Path('samples.txt').read_bytes();worlds={}
for line in data.splitlines():
    m,n,r,t,*obs=line.split()
    obs=list(map(float,obs));assert len(obs)==20 and all(map(math.isfinite,obs))
    w=worlds.setdefault((int(m),int(n)),[[],[],[]])[int(r)-1]
    assert len(w)==int(t)
    w.append(obs)
ref=worlds[320,321]
def mixed(ds):return [[z-x-y for x,y,z in zip(*triple)] for triple in zip(*ds)]
def rel(x,y,t):return math.sqrt(sum((a-b)**2 for i in range(t+1) for a,b in zip(x[i],y[i]))/sum(b*b for row in y[:t+1] for b in row))
rows=[]
for (m,n),v in worlds.items():
    assert all(len(x)==241 for x in v)
    bound=min(m-3,n-6)
    assert all(a[:bound]==b[:bound] for a,b in zip(v,ref))
    row=dict(m=m,n=n,sites=5*m*m*n,earliest=bound)
    for name,x,y in [('mixed',mixed(v),mixed(ref)),('all',v[2],ref[2])]:
        row[name]=[rel(x,y,t) for t in (20,40,80,120,180,240)]
        row[name+'_onset']=next((i for i in range(241) if max(abs(a-b) for a,b in zip(x[i],y[i]))>1e-8),None)
    rows.append(row)
    print(m,n,row['mixed_onset'],' '.join(f'{x:.4g}' for x in row['mixed']))
def cpu(m,n):
    coords=[(x,y,w,r) for w in range(n) for y in range(m) for x in range(m) for r in range(5)]
    ids={a:i for i,a in enumerate(coords)}
    def site(x,y,w,r):return ids[x%m,y%m,w%n,r%5]
    links=[[site(x+d,y,w,r) for d in (1,-1)]+[site(x,y+d,w,r+x*d) for d in (1,-1)]+[site(x,y,w+d,r) for d in (1,-1)] for x,y,w,r in coords]
    idx=[site(x,y,w,r) for x,y,w in [(0,0,0),(3,0,0),(0,3,0),(0,0,3)] for r in range(5)]
    err=0
    for k in range(1,4):
        p=[0.]*len(ids);u=p.copy()
        if k&1:u[0]=1.
        if k&2:u[site(0,0,-3,0)]=.1
        for t in range(61):
            err=max(err,max(abs(u[i]-z) for i,z in zip(idx,worlds[m,n][k-1][t])))
            p,u=u,[2*x-p[i]+.04*(sum(u[j] for j in links[i])+(-7+.1*math.log(max(x*x,1e-100)))*x) for i,x in enumerate(u)]
    return err
err=cpu(10,9);print('CPU',err)
assert len(rows)==16 and err<1e-10
Path('results.json').write_text(json.dumps(dict(rows=rows,sha256=hashlib.sha256(data).hexdigest(),max_cpu_diff=err),indent=2)+'\n')
