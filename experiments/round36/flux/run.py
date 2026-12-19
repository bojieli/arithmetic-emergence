"""Static cylindrical field test. Uses a C++17 compiler and Python standard library."""
import json,math,os,subprocess,tempfile
from pathlib import Path
base=Path(__file__).resolve().parent
keys='iterations update omega charge energy magnetic electric virial_fraction dipole max_abs_rhoA flux5 peak matter_residual outer_amplitude electric_residual magnetic_residual peak_radius flux10 flux20'.split()
rows=[]
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'solve'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',str(base/'solve.cpp'),'-o',str(exe)],check=True)
    def run(r=1,m=1,g2=.01,h=.25,L=24):
        params=dict(r=r,m=m,g2=g2,h=h,box=L)
        raw=subprocess.check_output([str(exe),*map(str,params.values())],text=True)
        vals=list(map(float,raw.split()))
        assert len(vals)==len(keys) and all(map(math.isfinite,vals))
        row={**params,**dict(zip(keys,vals))}
        rows.append(row)
        print(*params.values(),row['iterations'],row['flux5'],row['magnetic'],row['virial_fraction'],row['matter_residual'],flush=True)
        assert row['iterations']<30000 and row['max_abs_rhoA']<abs(m)
        assert row['flux5']*m>=0 and row['magnetic']>=0
        return row
    a=run()
    b=run(r=-1)
    c=run(m=-1)
    assert a['flux5']==b['flux5']==-c['flux5']
    assert a['energy']==b['energy']==c['energy']
    run(g2=0)
    run(g2=.005)
    run(m=2)
    run(h=.5)
    run(h=.125)
    run(L=32)
    run(g2=.1)
    run(g2=.1,L=40)
    run(g2=.1,L=48)
(base/'results.json').write_text(json.dumps(dict(runs=rows),indent=2)+'\n')
