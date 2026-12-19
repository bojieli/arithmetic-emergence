import math,os,subprocess,tempfile,json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
fields='t E Q I I5 fraction center width peak core disjoint major far Q5 angular_frequency forcing relative_error isolated_ratio temporal overlap released_center released_width'.split()
for b in range(-16,17,4):fields.extend([k+str(b) for k in ('re','im','parents','full')])
def run(cfg):
    n,sub,L,r,s,diag,seed,A,phase,sep,mask,T,release=cfg
    raw=subprocess.check_output([exe,*map(str,cfg)],text=True)
    t=[dict(zip(fields,map(float,row.split()))) for row in raw.splitlines()]
    assert all(math.isfinite(z) for row in t for z in row.values())
    for row in t:
        if row['t']<release:
            for key in ('relative_error','isolated_ratio','overlap','released_center','released_width'):row[key]=None
    E=max(abs(u['E']/t[0]['E']-1) for u in t)
    Q=max(abs(u['Q']/t[0]['Q']-1) for u in t)
    print(cfg,E,Q,[(z['t'],round(z['fraction']*1e6,2),round(z['center'],3),round(z['width'],2),z['peak'],round(z['major'],3),round(z['angular_frequency'],3),round(z['forcing'],3),round(z['relative_error'] or 0,3)) for z in t[32::32]],flush=True)
    for row in t:
        if row['fraction']<1e-16:
            for key in fields[6:22]:row[key]=None
    return dict(config=cfg,energy_drift=E,charge_drift=Q,trace=t)
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'pulse'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',Path(__file__).with_name('pulses.cpp'),'-o',exe],check=True)
    configs=[(n,sub,L,1,4,1,1,.3,0,16,3,96,48) for n,sub,L in [(2,4,60),(2,8,60),(2,4,80),(4,4,60)]]
    configs.extend([(4,4,60,1,4,1,0,.0075,0,16,4,48,16),(4,4,60,-1,-4,1,1,.3,0,16,3,64,48)])
    with ThreadPoolExecutor(2) as pool:runs=list(pool.map(run,configs))
Path(__file__).with_name('results.json').write_text(json.dumps(runs,indent=1)+'\n')
