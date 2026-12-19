from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import math as m,os,subprocess,tempfile,json
fields='t energy charge intensity Px Py other_intensity_fraction other_charge_fraction'.split()+[s+str(j) for j in (0,1) for s in 'i q x y px py phase amplitude transmitted core'.split()]
def fit(x):return sum((i-4)*a for i,a in enumerate(x))/60
def test(cfg):
    n,sub,pad,which,b=cfg
    lines=subprocess.check_output([exe,*map(str,cfg)],text=True).splitlines()
    rows=[dict(zip(fields,map(float,line.split()))) for line in lines]
    assert len(rows)==37 and all(m.isfinite(x) for r in rows for x in r.values())
    a,z=rows[0],rows[-1]
    out=dict(n=n,h=2/n,p=3*n*n,sub=sub,pad=pad,which=which,offset=b,
        energy_error=max(abs(r['energy']/a['energy']-1) for r in rows),
        charge_error=max(abs(r['charge']/a['charge']-1) for r in rows),
        Py_drift=max(abs(r['Py']-a['Py']) for r in rows),
        mix=max(r['other_intensity_fraction'] for r in rows),final_mix=z['other_intensity_fraction'],modes=[],trace=rows)
    for j in ('0','1'):
        if which!=2 and str(which)!=j:continue
        phase=[0.]
        for y,x in zip(rows,rows[1:]):phase.append(phase[-1]+m.remainder(x['phase'+j]-y['phase'+j],m.tau))
        x=[r['x'+j] for r in rows];y=[r['y'+j] for r in rows]
        out['modes'].append(dict(mode=int(j),pre=fit(phase[:9]),post=fit(phase[-9:]),vx=fit(x[-9:]),vy=fit(y[-9:]),
            relative_charge_change=z['q'+j]/a['q'+j]-1,transmitted=z['transmitted'+j],core=z['core'+j],dy=y[-1]-y[0],dpy=z['py'+j]-a['py'+j]))
    print(cfg,out['energy_error'],out['charge_error'],out['Py_drift'],out['final_mix'],[(u['dy'],u['dpy']) for u in out['modes']],flush=True)
    return out
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'mix'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',Path(__file__).with_name('field.cpp'),'-o',exe],check=True)
    configs=[(n,1,0,2,b) for n in (2,3,4) for b in (0,2,4)]
    configs.extend([(4,1,0,2,-4),(4,1,0,0,4),(4,1,0,1,4),(3,2,0,2,4),(3,1,4,2,4)])
    configs.extend([(4,1,4,2,b) for b in (6,8,10)]+[(4,1,4,which,10) for which in (0,1)])
    impulse=Path(d)/'predict'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',Path(__file__).with_name('impulse.cpp'),'-o',impulse],check=True)
    theory=[dict(zip(['inverse_spacing','offset','prediction'],map(float,row.split()))) for row in subprocess.check_output([impulse],text=True).splitlines()]
    with ThreadPoolExecutor(2) as pool:runs=list(pool.map(test,configs))
Path(__file__).with_name('results.json').write_text(json.dumps(dict(theory=theory,runs=runs),indent=1,allow_nan=False)+'\n')
