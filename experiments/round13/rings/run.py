from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import json,os,tempfile,subprocess
fields='time energy charge pierced bad_degree winding radius axial_position axial_spread circulation_moment tube_fraction min_density components nodes weighted_position original_fraction'.split()
def loop(r):return r['components']==1 and r['bad_degree']==0 and r['nodes']==r['pierced'] and abs(r['winding'])==1
def run(cfg):
    rows=subprocess.check_output([exe,*map(str,cfg)],text=True).splitlines()
    t=[dict(zip(fields,map(float,row.split()))) for row in rows]
    assert all(len(r)==len(fields) for r in t)
    x=t[0];y=t[-1]
    drift=max(abs(r['energy']/x['energy']-1) for r in t)
    dm=max(abs(r['charge']-x['charge']) for r in t)
    count=sum(loop(r) for r in t)
    loss=next((r['time'] for r in t if not loop(r)),None)
    empty=next((r['time'] for r in t if r['pierced']==0),None)
    disp=y['weighted_position']-x['weighted_position'] if loop(y) else None
    print(cfg,count,loss,empty,disp,y['radius'],y['tube_fraction'] if loop(y) else None,drift,dm,flush=True)
    return dict(config=dict(zip('side steps_per_time orientation duration launch_radius phase_noise polygon_sides shift b speed'.split(),cfg)),trajectory=t,one_loop_samples=count,first_loss=loss,first_no_winding=empty,energy_drift=drift,absolute_charge_drift=dm,weighted_displacement=disp)
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'ring'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',Path(__file__).with_name('ring.cpp'),'-o',exe],check=True)
    configs=[(48,m,1,20,5,0,64,0,B,v) for m in (16,32) for B in (0,-1,-4) for v in (0,.25)]
    configs.extend((60,16,1,20,5,0,64,0,B,0) for B in (0,-1,-4))
    configs.extend((48,16,-1,20,5,0,64,0,B,0) for B in (0,-1,-4))
    configs.extend((N,m,1,80,5,0,64,0,-4,0) for N,m in [(48,16),(48,32),(60,16)])
    with ThreadPoolExecutor(4) as pool:runs=list(pool.map(run,configs))
Path(__file__).with_name('results.json').write_text(json.dumps(runs,indent=1)+'\n')
