import subprocess, tempfile, json, math, os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
base=Path(__file__).resolve().parent
def run(config):
    n,sub,L,T,lam,eps,c,r,S=config
    lines=subprocess.check_output([exe,*map(str,(n,sub,L,1,4,1,S,.3,0,16,3,T,0,0,.2,-.75,.3,lam,eps,c,r))],text=True).splitlines()
    names='t E Q incoming output i5 o5 purity x width core beyond far_purity K shape'.split()
    rows=[dict(zip(names,map(float,line.split()))) for line in lines]
    assert all(len(z)==len(names) and all(math.isfinite(v) for v in z.values()) for z in rows)
    def drift(k):return max(abs(t[k]/rows[0][k]-1) for t in rows)
    for z in rows:
        z['yield']=z['o5']/rows[0]['incoming']
        if z['o5']<1e-17:
            for k in names[7:]:z[k]=None
    z=rows[-1]
    speed=(z['x']-rows[-11]['x'])/20 if z['x']!=None else None
    print(config,*[round(z[k],6) if z[k]!=None else None for k in ('yield','purity','x','width','core','beyond','far_purity','shape')],flush=True)
    return dict(config=config,energy_drift=drift('E'),charge_drift=drift('Q'),speed=speed,trace=rows)
def trial(lam=1,eps=0,c=-16,r=8,n=2,sub=4,L=74,T=96,S=1):
    return n,sub,L,T,lam,eps,c,r,S
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'couple'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',base/'couple.cpp','-o',exe],check=True)
    scan=[trial(lam,c=c,r=r) for c in (-12,-20) for r in (6,10,14) for lam in (.3,.6,1.,1.5)]

    def selected(**kw):
        return trial(.6,c=-20,r=6,n=4,**kw)
    cases=dict(base=selected(),leak_low=selected(eps=.001),leak_high=selected(eps=.01),leak_mid=selected(eps=.003),all_modes=selected(eps=1),no_seed=selected(S=0),off=trial(0,c=-20,r=6),coarse=trial(.6,c=-20,r=6),later=selected(T=132,L=108),dt=selected(sub=8),near=trial(.65,c=-21,r=6,n=4))
    with ThreadPoolExecutor(3) as pool:
        tests=dict(zip(cases,pool.map(run,cases.values())))
        runs=list(pool.map(run,scan))
    assert max(x['charge_drift'] for x in tests.values())<1.e-9
    assert tests['off']['trace'][-1]['output']==0
    assert tests['no_seed']['trace'][-1]['output']<1.e-16
(base/'results.json').write_text(json.dumps(dict(tests=tests,scan=runs),indent=1)+'\n')
