"""Run with Python 3 and a C++17 compiler. Only standard libraries are required."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess, json, os, math
base=Path(__file__).resolve().parent
keys='energy rel_energy_error rel_charge_error gauss_error phase_drift max_label_error min_visibility min_amplitude max_amplitude max_wilson_angle peak_field_fraction final_scalar_fraction final_label_error mistaken samples final_center_a max_loop_step max_adjusted_error adjusted_failures principal_failures'.split()
rows=[]
with TemporaryDirectory() as folder:
    exe=Path(folder)/'evolve'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',str(base/'evolve.cpp'),'-o',str(exe)],check=True)
    def run(r,e,m,h=.1,dt=.008,R=48,cadence=.2):
        args=dict(r=r,e=e,m=m,h=h,dt=dt,T=32,R=R,cadence=cadence)
        raw=subprocess.check_output([str(exe),*map(str,args.values())],text=True)
        vals=list(map(float,raw.split()))
        assert len(vals)==len(keys) and all(map(math.isfinite,vals))
        row={**args,**dict(zip(keys,vals))}
        for k in ('mistaken','samples','adjusted_failures','principal_failures'): row[k]=int(row[k])
        assert row['gauss_error']<1.e-10 and row['rel_charge_error']<1.e-10
        rows.append(row)
        return row
    for r in range(12):
        uncharged=run(r,0,0)
        for e in (.05,.1,.2):
            for m in (0,1):
                p=run(r,e,m)
                p['drift_minus_control']=p['phase_drift']-uncharged['phase_drift']
    grid=rows[:]
    for r,e,m in [(1,.1,0),(1,.1,1),(11,.2,0),(11,.2,1),(11,0,0)]:
        for h,dt in [(.2,.02),(.1,.01),(.05,.005),(.1,.004)]:
            run(r,e,m,h,dt)
    run(-1,.1,1)
    run(11,.2,1,R=64)
    run(11,.2,2)
    run(11,.2,3)
    run(11,.2,4)
    run(11,.2,6)
    for cadence in (.4,.8,1.6,3.2,6.4):
        for m in (0,1):
            run(11,.2,m,cadence=cadence)
    assert max(p['max_adjusted_error'] for p in rows if p['cadence']==.2)<1e-12
    assert max(p['rel_energy_error'] for p in grid)<4e-5
    assert any(p['adjusted_failures'] for p in rows)
summary=[]
for e in (.05,.1,.2):
    for m in (0,1):
        group=[p for p in grid if p['e']==e and p['m']==m]
        summary.append(dict(e=e,m=m,failures={p['r']:p['mistaken'] for p in group if p['mistaken']},
            worst_angle=max(p['max_label_error'] for p in group),min_visibility=min(p['min_visibility'] for p in group)))
data=dict(summary=summary,runs=rows)
(base/'results.json').write_text(json.dumps(data,indent=2)+'\n')
print(*summary,sep='\n')
