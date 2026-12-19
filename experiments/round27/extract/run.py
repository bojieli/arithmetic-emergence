from pathlib import Path
import math as m,os,subprocess,tempfile,json
from concurrent.futures import ThreadPoolExecutor
fields='t E Q I I5 fraction center width peak core disjoint major far Q5 angular_frequency forcing relative_error isolated_ratio temporal overlap released_center released_width pure ratio peak_core peak_purity peak_intensity peak_total re im momentum velocity gaussian'.split()
def run(cfg):
    raw=subprocess.check_output([exe,*map(str,cfg)],text=True)
    t=[dict(zip(fields,map(float,row.split()))) for row in raw.splitlines()]
    assert all(m.isfinite(z) for row in t for z in row.values())
    for row in t:
        if row['t']<cfg[12]:
            for key in ('relative_error','isolated_ratio','overlap','released_center','released_width'):row[key]=None
    E=max(abs(u['E']/t[0]['E']-1) for u in t)
    Q=max(abs(u['Q']/t[0]['Q']-1) for u in t)
    for row in t:
        if row['fraction']<1e-16:
            for key in fields[6:]:row[key]=None
    z=t[-1]
    if cfg[0]>2:print(cfg[13:],round(z['fraction']*1e6,2),round(z['center'],2),round(z['width'],2),z['peak'],round(z['core'],3),round(z['peak_core'],3),round(z['pure'],3),round(z['peak_purity'],4),round(z['overlap'],3),flush=True)
    n=cfg[0]
    def K(r,a,v):
        return v*m.sqrt((1.3-.2*m.log(a)+.75*(2*n*n*m.sin(m.pi*r/(12*n*n)))**2)/(1-v*v))
    pred=K(1,cfg[7],cfg[14])+K(4,cfg[16],cfg[15])-K(0,cfg[6],cfg[13]) if cfg[6] else None
    speed=(z['center']-t[-11]['center'])/20
    return dict(nominal_K=pred,late_speed=speed,config=cfg,energy_drift=E,charge_drift=Q,trace=t)
def trial(v1,v4,A=.3,S=1,v0=0,n=2,T=80,L=68,sub=4,meet=20,release=52,phase=0,D=None):
    return (n,sub,L,1,4,1,S,A,phase,meet,3,T,release,v0,v1,v4,A if D==None else D)
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'pulse'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',Path(__file__).with_name('pulses.cpp'),'-o',exe],check=True)
    import random
    rng=random.Random(176032)
    scan=[trial(a,b) for a in (.2,.4,.6,.75) for b in (-.3,-.5,-.65,-.75)]
    scan+=[trial(rng.choice([-.55,-.35,-.15,.15,.35,.55]),rng.choice([-.6,-.4,-.2,.2,.4,.6]),A=rng.choice([.2,.5,1.0]),S=rng.choice([.12,.3,.5,1]),v0=rng.choice([-.6,-.4,.4,.6]),D=rng.choice([.2,.5,1.0])) for _ in range(90)]
    scan+=[trial(v,-.6,A=x,S=.5,v0=w,D=.5) for w in (-.72,-.66,-.6,-.54,-.48) for x in (.12,.2,.33,.5) for v in (0.,.15,.3)]
    scan+=[trial(.15,v4,A=.2,S=S,v0=v0,D=D,T=104,L=80,release=64) for v0,v4 in [(-.54,-.6),(-.6,-.6),(-.65,-.6),(-.54,-.5),(-.5,-.5),(-.4,-.4)] for S in (.3,.5,.7) for D in (.3,.5,.7)]

    def compact(v1=.2,v4=-.75,**kw):
        return trial(v1,v4,T=72,release=44,meet=16,L=60,**kw)
    def purity(v1=.15,**kw):
        return trial(v1,-.6,A=.2,S=.5,v0=-.6,D=.5,**kw)
    direct=list(compact(n=4,S=0,D=.02))
    direct[10]=4
    direct[15]=-.15
    fast=direct.copy()
    fast[15]=-.69
    fast[2]=76
    cases=dict(finer=compact(n=6),fast=fast,compact=compact(n=4),coarse=compact(),near=compact(.23,-.74,n=4),dt=compact(n=4,sub=8),ordinary=compact(.5,-.5,n=4),pure=purity(n=4),pure_near=purity(.18,n=4),pure_coarse=purity(),direct=direct,longer=trial(.2,-.75,n=4,T=96,L=80,release=44,meet=16))
    with ThreadPoolExecutor(3) as pool:
        results=dict(zip(cases,pool.map(run,cases.values())))
        screen=list(pool.map(run,scan))
    for x in screen:
        x['end']=x.pop('trace')[-1]
    assert results['direct']['trace'][-1]['gaussian']>.99
    assert max(x['charge_drift'] for x in results.values())<1.e-8
    assert all(x['trace'][0]['fraction']<1.e-20 for k,x in results.items() if k not in ('direct','fast'))
Path(__file__).with_name('results.json').write_text(json.dumps(dict(results=results,screen=screen),indent=1)+'\n')
