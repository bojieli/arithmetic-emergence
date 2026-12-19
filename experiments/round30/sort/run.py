import subprocess, tempfile, json, math, os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
base=Path(__file__).resolve().parent
def trial(r=1,n=2,sub=6,D=22,lam=.12,S=1,mask=3,T=84,L=64,c=-18,R=8,s=4):
    return r,n,sub,D,lam,S,mask,T,L,c,R,s
def run(config):
    r,n,sub,D,lam,S,mask,T,L,c,R,s=config
    lines=subprocess.check_output([exe,*map(str,(n,sub,L,r,s,1,S,.3,0,16,mask,T,0,0,.2,-.75,.3,lam,D,c,R))],text=True).splitlines()
    names='power target purity x width core beyond far_power'.split()
    rows=[]
    for l in lines:
        a=list(map(float,l.split()))
        assert len(a)==29 and all(math.isfinite(x) for x in a)
        row=dict(zip('t energy charge incoming target_input'.split(),a))
        outputs={}
        for q in range(3):
            z=dict(zip(names,a[5+8*q:]))
            if z['target']<1.e-17:
                for key in names[2:-1]:z[key]=None
            outputs[q+5]=z
        row['receivers']=outputs
        rows.append(row)
    def drift(k):return max(abs(t[k]/rows[0][k]-1) for t in rows)
    a=rows[-1]['receivers']
    print(config,[(round(x['power']*1e6,3),round(x['target']*1e6,3),round(x['purity'] or 0,3),round(x['core'] or 0,3),round(x['x'] or 0,2)) for x in a.values()],flush=True)
    ports=sorted(a,key=lambda q:a[q]['far_power'],reverse=True)
    winner=ports[0] if a[ports[0]]['far_power']>a[ports[1]]['far_power'] else None
    return dict(config=config,energy_drift=drift('energy'),charge_drift=drift('charge'),readout=winner,trace=rows)
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'sort'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',base/'sort.cpp','-o',exe],check=True)

    cases={f'fine{r+4}':trial(r,n=4) for r in (1,2,3)}
    cases.update({f'coarse{r+4}_D{D}':trial(r,D=D) for D in (22,10,0) for r in (1,2,3)})
    cases.update({f'single{r+4}':trial(r,mask=4,S=0,T=64) for r in (-1,1,2,3,5)})
    cases.update(no_seed=trial(S=0),disconnected=trial(lam=0),half_step=trial(sub=12))
    cases.update({f'middle{r+4}':trial(r,n=3) for r in (1,2,3)})
    cases.update(held23=trial(2,s=3),held15=trial(1,s=5),held25=trial(2,s=5))
    with ThreadPoolExecutor(3) as pool:tests=dict(zip(cases,pool.map(run,cases.values())))
    for test in tests.values():
        assert test['charge_drift']<1e-8
    assert all(x['power']==0 for x in tests['disconnected']['trace'][-1]['receivers'].values())
(base/'results.json').write_text(json.dumps(tests,indent=1)+'\n')
