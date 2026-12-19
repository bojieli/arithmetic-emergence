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
    return dict(config=dict(zip('side steps_per_time orientation duration launch_radius phase_noise polygon_sides shift b speed h'.split(),cfg)),trajectory=t,one_loop_samples=count,first_loss=loss,first_no_winding=empty,energy_drift=drift,absolute_charge_drift=dm,weighted_displacement=disp)
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'ring'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',Path(__file__).with_name('ring.cpp'),'-o',exe],check=True)
    configs=[(int(side/h),m,1,8,5,0,64,0,B,0,h) for h,side,m in [(1,32,32),(.5,32,32),(.5,32,64),(.5,40,32)] for B in (0,-4)]
    with ThreadPoolExecutor(4) as pool:runs=list(pool.map(run,configs))
import math as m
def clock(h,b):
    # Independent positive power iteration on 8 I minus the planar operator.
    p=round(12/h**2)
    diag=[4+2*m.cos(m.tau*i/p) for i in range(p)]
    u=[1/m.sqrt(p)]*p
    for _ in range(1500):
        z=[diag[i]*u[i]+u[i-1]+u[(i+1)%p] for i in range(p)]
        n=m.sqrt(sum(a*a for a in z))
        if max(abs(z[i]-n*u[i]) for i in range(p))<1e-14:break
        u=[a/n for a in z]
    residual=max(abs(z[i]-n*u[i]) for i in range(p))
    assert residual<1e-13
    lam=8-n
    c=1/m.sqrt(1+b*b/2)
    speed=.6*c
    def omega(q):
        K=(lam+4*m.sin(h*q/2)**2)/(h*h)
        a=K+1+b*b/2
        return m.sqrt(K*(K+2)/(a+m.sqrt(a*a-K*(K+2))))
    step=1e-5
    def velocity(q):return (omega(q+step)-omega(q-step))/(2*step)
    q=0.
    while q<m.pi/h and velocity(q)<speed:q+=.005
    assert q<m.pi/h
    lo=q-.005;hi=q
    for _ in range(40):
        q=(lo+hi)/2
        if velocity(q)<speed:lo=q
        else:hi=q
    rate=(omega(q)-speed*q)/omega(0)
    print('clock',h,b,p,lam,rate)
    return dict(h=h,b=b,p=p,lam=lam,residual=residual,physical_speed=speed,q=q,rate=rate,reference=.8)
clocks=[clock(h,b) for h in (1,.5) for b in (0,-4)]
for r in runs:r['config']['p']=round(12/r['config']['h']**2)
assert all(r['first_loss']==(None if r['config']['b']==-4 else 4 if r['config']['h']==.5 else 3.75) for r in runs)
Path(__file__).with_name('results.json').write_text(json.dumps(dict(rings=runs,clocks=clocks),indent=1)+'\n')
