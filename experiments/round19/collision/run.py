from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import math as m,os,subprocess,tempfile,json
fields='t energy charge intensity peak other_intensity_fraction other_charge_fraction'.split()+[s+str(j) for j in (0,1) for s in 'i q x rms phase amplitude transmitted core'.split()]
def fit(x):return sum((i-10)*a for i,a in enumerate(x))/385
def test(cfg):
    n,sub,L,which,v,skew=cfg
    lines=subprocess.check_output([exe,*map(str,cfg)],text=True).splitlines()
    rows=[dict(zip(fields,map(float,line.split()))) for line in lines]
    assert len(rows)==97 and all(m.isfinite(x) for r in rows for x in r.values())
    a,b=rows[0],rows[-1]
    out=dict(n=n,p=12*n*n,sub=sub,L=L,which=which,v=v,skew=skew,
        energy_error=max(abs(r['energy']/a['energy']-1) for r in rows),
        charge_error=max(abs(r['charge']/a['charge']-1) for r in rows),
        mix=max(r['other_intensity_fraction'] for r in rows),final_mix=b['other_intensity_fraction'],modes=[],trace=rows)
    for j in ('0','1'):
        if which!=2 and str(which)!=j:continue
        phase=[0.]
        for z,y in zip(rows,rows[1:]):phase.append(phase[-1]+m.remainder(y['phase'+j]-z['phase'+j],m.tau))
        x=[r['x'+j] for r in rows]
        out['modes'].append(dict(mode=int(j),pre=fit(phase[:21]),post=fit(phase[-21:]),velocity_in=fit(x[:21]),velocity_out=fit(x[-21:]),
            relative_charge_change=b['q'+j]/a['q'+j]-1,transmitted=b['transmitted'+j],core=b['core'+j]))
    print(cfg,out['energy_error'],out['charge_error'],out['mix'],out['final_mix'],out['modes'],flush=True)
    return out
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'mix'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',Path(__file__).with_name('mix.cpp'),'-o',exe],check=True)
    configs=[(n,4,40,q,.5,0) for n in (1,2,3,4) for q in (0,1,2)]
    configs.extend([(2,8,40,2,.5,0),(2,4,48,2,.5,0),(2,4,40,2,.5,.37)])
    with ThreadPoolExecutor(3) as pool:runs=list(pool.map(test,configs))
Path(__file__).with_name('results.json').write_text(json.dumps(runs,indent=1,allow_nan=False)+'\n')
assert max(r['charge_error'] for r in runs)<1e-10
assert max(r['mix'] for r in runs if r['which']!=2)<1e-10
assert all(r['final_mix']>.001 for r in runs if r['which']==2)
