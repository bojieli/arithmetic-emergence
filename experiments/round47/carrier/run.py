"""Recompute transport metrics locally from double-precision GPU histories."""
import json,math,hashlib
from pathlib import Path
from launch import scans
ref=json.loads(Path('../../round43/sameobject/results.json').read_text())['runs']
cpu={(m,v):r for r in ref for m,v,div,e,f,c in [r['case']] if (div,e,f,c)==(5,.01,1,1)}
data={};checks={}
for s,sizes in scans.items():
    file=Path(s+'.txt')
    assert file.exists()
    checks[s]=hashlib.sha256(file.read_bytes()).hexdigest()
    for line in file.read_text().splitlines():
        m,n,v,t,*y=map(float,line.split())
        assert len(y)==9 and all(map(math.isfinite,y))
        r=data.setdefault((int(m),int(n),v),[])
        if t<len(r):assert r[int(t)]==y
        else:
            assert t==len(r)
            r.append(y)
    for m,n,T in sizes:
        for v in ([0,.5,.6] if s=='fast' else [0,.4]):
            assert len(data[m,n,v])>=T+1
def rate(r,k):
    phase=[0.]
    for u,v in zip(r,r[1:]):phase.append(phase[-1]+math.remainder(v[k]-u[k],math.tau))
    mid=(len(r)-1)/2
    return sum((i-mid)*q for i,q in enumerate(phase))/sum((i-mid)**2 for i in range(len(r)))
def one(r,z):
    speeds=[b[0]-a[0] for a,b in zip(r,r[1:])]
    assert max(map(abs,speeds))<1
    P=sum(math.sqrt(1-q*q) for q in speeds)/len(speeds)
    c,d=(rate(r,k)/rate(z,k) for k in (4,6))
    return dict(speed=sum(speeds)/len(speeds),P=P,carrier=c,tag=d,diff=d-c,carrier_error=c-P,tag_error=d-P,
        min_core=min(a[3] for a in r),rest_min_core=min(a[3] for a in z),gap=max(abs(a[1]) for a in r),
        min_tag_amplitude=min(a[7] for a in r),max_energy_change=max(abs(a[2]/r[0][2]-1) for a in r),
        max_phase_increment=max(abs(math.remainder(b[6]-a[6],math.tau)) for a,b in zip(r,r[1:])),
        tag_norm_ratio=r[-1][8]/r[0][8],rest_rates=[rate(z,k) for k in (4,6)])
results=[];cpu_check=[]
for (m,n,v),r in sorted(data.items()):
    if not v:continue
    z=data[m,n,0]
    obj=dict(m=m,n=n,v=v,sites=5*m*m*n,windows={})
    for a,b in ((0,60),(0,120),(120,240),(0,240),(240,480),(0,480)):
        if b>=len(r):continue
        w=one(r[a:b+1],z[a:b+1])
        obj['windows'][f'{a}-{b}']=w
        if b==120 and n==121 and (m,v) in cpu:
            e=cpu[m,v]['energy']
            cpu_check.append(dict(m=m,v=v,errors=[w[k]-x for k,x in [('speed',e['v']),('carrier',e['carrier']['ratio']),('tag',e['tag']['ratio']),('min_core',cpu[m,v]['min_core'])]]))
        if a==0 and b>=120:print(m,n,v,b,*[round(w[k],7) for k in ('speed','P','carrier','tag','diff','min_core','gap','min_tag_amplitude')])
    results.append(obj)
print(cpu_check)
assert cpu_check and max(abs(x) for obj in cpu_check for x in obj['errors'])<1e-6
Path('results.json').write_text(json.dumps(dict(sha256=checks,fields='m n v t X tag_gap H tag_core carrier_phase carrier_abs tag_phase tag_abs tag_norm',cpu_check=cpu_check,runs=results),indent=2)+'\n')
