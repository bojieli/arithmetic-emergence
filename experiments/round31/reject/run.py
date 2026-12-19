import subprocess, tempfile, json, math, os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
base=Path(__file__).resolve().parent
def trial(r=1,n=2,sub=6,D=22,lam=.12,S=1,mask=3,T=84,L=64,c=-18,R=8,s=4,err=0):
    return r,n,sub,D,lam,S,mask,T,L,c,R,s,err
def run(config):
    r,n,sub,D,lam,S,mask,T,L,c,R,s,err=config[:13]
    lines=subprocess.check_output([exe if len(config)==13 else cyc,*map(str,(n,sub,L,r,s,1,S,.3,0,16,mask,T,0,0,.2,-.75,.3,lam,D,c,R,err))],text=True).splitlines()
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
    print(config,[(round(x['far_power']*1e6,3),round(x['purity'] or 0,3)) for x in a.values()],flush=True)
    ports=sorted(a,key=lambda q:a[q]['far_power'],reverse=True)
    winner=ports[0] if a[ports[0]]['far_power']>a[ports[1]]['far_power'] else None
    return dict(config=config,energy_drift=drift('energy'),charge_drift=drift('charge'),readout=winner,trace=rows)
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'sort'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',base/'sort.cpp','-o',exe],check=True)


    cases={f'fine{r}{s}':trial(r,s=s,n=4) for r,s in ((1,5),(2,5),(1,6))}
    for r,s in ((1,5),(2,5),(1,6),(5,1),(5,2),(6,1),(2,3),(1,4),(2,4),(3,4)):
        for tag,e in [('even',-1),('odd',0)]:
            cases[f'{tag}{r}{s}']=trial(r,s=s,err=e)
    for r,s in ((1,5),(2,5),(1,6)):
        for e in (.01,.05,.1,.2):
            cases[f'error{r}{s}_{e}']=trial(r,s=s,err=e)
    cases.update(no_seed=trial(1,s=5,S=0),direct=trial(1,s=5,mask=2,S=0),half_step=trial(1,s=5,sub=12))
    cyc=Path(d)/'cycle'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',base/'cycle.cpp','-o',cyc],check=True)
    phase={f'cycle{r}{s}':trial(r,s=s)+(3,) for r,s in ((1,5),(2,5),(1,6),(5,1),(5,2),(6,1),(2,3),(1,4),(2,4),(3,4))}
    phase.update(cycleFine16=trial(1,s=6,n=4)+(3,),cycleErr16=trial(1,s=6,err=.05)+(3,),cycleNoSeed16=trial(1,s=6,S=0)+(3,))
    cases={**phase,**cases}
    held={f'held{r}_{s}_{tag}':trial(r,s=s,err=e)+tail for r,s in ((3,2),(4,1),(4,2),(4,3),(-1,6),(-1,7),(-1,8),(-2,7)) for tag,e,tail in [('even',-1,()),('odd',0,()),('cycle',0,(3,))]}
    cases.update(held)
    cases.update(held43mid=trial(4,s=3,n=3)+(3,),held43fine=trial(4,s=3,n=4)+(3,))
    with ThreadPoolExecutor(3) as pool:tests=dict(zip(cases,pool.map(run,cases.values())))
    for test in tests.values():
        assert test['charge_drift']<1e-8
    assert all(x['power']==0 for x in tests['direct']['trace'][-1]['receivers'].values())
(base/'results.json').write_text(json.dumps(tests,indent=1)+'\n')
