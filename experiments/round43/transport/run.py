from pathlib import Path
import tempfile,subprocess,os,json
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'packet'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',root/'packet.cpp','-o',exe],check=True)
    raw=subprocess.check_output([exe],text=True).splitlines()
fields='m d axis eps twist E direct residual t amplitude energy ball slab variance tag_slab coherence center tag_coherence tag_center separability shift'.split()
runs=[]
for line in raw:
    p=dict(zip(fields,map(float,line.split()),strict=True))
    if p['t']==0:runs.append([])
    runs[-1].append(p)
for run in runs:
    p=run[-1]
    if p['twist'] and p['m']==30 and p['E']==100:
        print(' '.join(str(round(p[key],5)) for key in 'd axis eps ball slab variance tag_slab coherence center tag_coherence tag_center separability shift'.split()))
print(len(runs),max(abs(run[0]['energy']/run[0]['E']-1) for run in runs),max(abs(row['energy']/row['E']-1) for run in runs for row in run))
print(max(abs(p[k]-q[k]) for p,q in zip(*runs[-2:]) for k in fields if k not in ('direct','amplitude','shift')))
assert len(runs)==59
assert max(abs(run[0]['energy']/run[0]['E']-1) for run in runs)<1e-11
assert max(abs(p[k]-q[k]) for p,q in zip(*runs[-2:]) for k in fields if k not in ('direct','amplitude','shift'))<1e-7
for run in runs[-4:-2]:
    p=run[-1]
    ctrl=next(r for r in runs if r[-1]['d']==3 and r[-1]['axis']==p['axis'] and r[-1]['eps']==p['eps'] and r[-1]['m']==30 and r[-1]['twist']==1)
    err=max(abs(a[k]-b[k]) for a,b in zip(run,ctrl) for k in ('center','slab','tag_center','tag_slab','separability'))
    print('scaled',p['E'],err)
    assert err<1e-8
Path(__file__).with_name('results.json').write_text(json.dumps(runs,indent=2)+'\n')
