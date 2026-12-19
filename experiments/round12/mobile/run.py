from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import json,os,tempfile,subprocess
fields='time energy excess_density pierced bad_degree winding radius axial_position axial_spread circulation_moment tube_fraction min_density components nodes weighted_position target_fraction'.split()
def run(cfg):
    rows=subprocess.check_output([exe,*map(str,cfg)],text=True).splitlines()
    t=[dict(zip(fields,map(float,row.split()))) for row in rows]
    assert all(len(r)==len(fields) for r in t)
    x=t[0];y=t[-1]
    drift=max(abs(r['energy']/x['energy']-1) for r in t)
    dm=max(abs(r['excess_density']/x['excess_density']-1) for r in t)
    count=sum(r['components']==1 and r['bad_degree']==0 and r['nodes']==r['pierced'] and abs(r['winding'])==1 for r in t)
    disp=y['weighted_position']-x['weighted_position']
    print(cfg,count,disp,y['radius'],min(r['tube_fraction'] for r in t),y['tube_fraction'],y['target_fraction'],drift,dm,flush=True)
    return dict(config=dict(zip('side steps_per_time orientation duration launch_radius phase_noise polygon_sides shift'.split(),cfg)),trajectory=t,one_loop_samples=count,energy_drift=drift,deficit_drift=dm,weighted_displacement=disp)
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'ring'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',Path(__file__).with_name('ring.cpp'),'-o',exe],check=True)
    configs=[(48,32,sgn,20,5,0,64,0) for sgn in (1,-1,0)]+[(64,32,1,20,5,0,64,0),(48,64,1,20,5,0,64,0),(48,32,1,20,5,0,128,0),(48,32,1,20,5,0,64,.25),(48,32,1,20,5,.15,64,0),(48,32,1,20,5,.4,64,0),(48,32,1,20,4,0,64,0),(48,32,1,20,6,0,64,0)]
    # Chosen by bisection of initial energy in [1, 1.15], before examining the control trajectory.
    configs.extend([(48,m,0,20,5,1.125893132388592,64,0) for m in (32,64)])
    with ThreadPoolExecutor(4) as pool:runs=list(pool.map(run,configs))
assert all(r['one_loop_samples']==41 for r in runs if r['config']['orientation'])
assert abs(runs[0]['trajectory'][0]['energy']/runs[-1]['trajectory'][0]['energy']-1)<1e-8
assert abs(runs[0]['weighted_displacement']+runs[1]['weighted_displacement'])<1e-6
Path(__file__).with_name('results.json').write_text(json.dumps(runs,indent=1)+'\n')
