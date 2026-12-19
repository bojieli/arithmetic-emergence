"""Regenerate particle.json with clang++ and Python >= 3.10."""
from pathlib import Path
import subprocess,tempfile,math,json,statistics
from collections import defaultdict
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'walk'
    subprocess.run(['clang++','-std=c++17','-O3',str(root/'particle.cpp'),'-o',str(exe)],check=True)
    lines=subprocess.check_output([exe],text=True).splitlines()
traces=defaultdict(list)
for l in lines:
    t,*x=l.split()
    if t=='defect':
        defect=dict(zip(('eigenvalue','residual','mass_at_center','omega'),map(float,x)))
    else:
        key='V'+x[0]+'_neighbor'+x[1]
        row=dict(zip(('tick','fixed_r1','best_r1','peak','participation','energy_drift','center','support_bound'),map(float,x[2:])))
        traces[key].append(row)
# Independent sparse dictionary of group words and update for first 12 steps
def verify(k):
    V=9 if k.startswith('V9') else 0
    u={(0,0,0):1.}
    if k.endswith('1'):u[1,0,0]=.1
    def evolve(u,old):
        w=defaultdict(float)
        for (x,y,z),a in u.items():
            w[x,y,z]+=a*(1-(V/4 if (x,y,z)==(0,0,0) else 0))
            for dx,dy in ((1,0),(0,1),(-1,0),(0,-1)):
                w[x+dx,y+dy,z+x*dy]+=a/4
        for p,v in old.items():w[p]-=v
        return w
    v={p:t/2 for p,t in evolve(u,{}).items()}
    for r in traces[k][:12]:
        assert abs(v[0,0,0]-r['center'])<1e-11
        assert abs(max(v.get(p,0)**2+u.get(p,0)**2 for p in set(v)|set(u))/(sum(t*t for t in v.values())+sum(t*t for t in u.values()))-r['peak'])<1e-11
        u,v=v,evolve(v,u)
summary={}
for k,v in traces.items():
    assert len(v)==48
    verify(k)
    s={x:statistics.mean(r[x] for r in v[-16:]) for x in ('fixed_r1','best_r1','peak','participation')}
    s['max_energy_drift']=max(r['energy_drift'] for r in v)
    assert s['max_energy_drift']<1e-8
    assert all(0<=r['peak']<=r['best_r1']+1e-12<=1.0000000001 for r in v)
    summary[k]=s
assert 13<defect['eigenvalue']<13.8 and defect['residual']<1e-6
print(summary,defect)
(root/'particle.json').write_text(json.dumps(dict(defect=defect,summary=summary,traces=traces),indent=2)+'\n')
