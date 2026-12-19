import subprocess, tempfile, json, math, os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
base=Path(__file__).resolve().parent
def run(config):
    n,sub,L,T=config
    lines=subprocess.check_output([exe,*map(str,(n,sub,L,1,4,1,1,.3,0,16,3,T,0,0,.2,-.75,.3))],text=True).splitlines()
    a=dict(zip('fraction K velocity amplitude center'.split(),map(float,lines[0].split())))
    names='x width core power charge energy gaussian peak'.split()
    trace=[]
    for line in lines[1:]:
        vals=list(map(float,line.split()))
        assert len(vals)==18 and all(math.isfinite(v) for v in vals)
        trace.append(dict(t=vals[0],isolated=dict(zip(names,vals[1:9])),control=dict(zip(names,vals[9:17])),overlap=vals[-1]))
    def summarize(q):
        rows=[t[q] for t in trace]
        def drift(k):return max(abs(t[k]/rows[0][k]-1) for t in rows)
        return dict(distance=rows[0]['x']-rows[-1]['x'],speed=(rows[-1]['x']-rows[0]['x'])/180,
            charge_drift=drift('charge'),energy_drift=drift('energy'),min_power=min(r['power']/rows[0]['power'] for r in rows),
            max_power=max(r['power']/rows[0]['power'] for r in rows),min_core=min(r['core'] for r in rows),min_gaussian=min(r['gaussian'] for r in rows))
    result=dict(config=config,launch=a,trace=trace,isolated=summarize('isolated'),control=summarize('control'),min_overlap=min(t['overlap'] for t in trace))
    assert abs(trace[0]['isolated']['power']/trace[0]['control']['power']-1)<1e-10
    assert result['isolated']['charge_drift']<1e-8
    print(config,result['isolated'],result['min_overlap'],flush=True)
    return result
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'pulses'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',base/'pulses.cpp','-o',exe],check=True)
    settings=dict(fine=[6,4,60,44],base=[4,4,60,44],coarse=[2,4,60,44],dt=[4,8,60,44],box=[4,4,80,44],later=[4,4,60,72])
    with ThreadPoolExecutor(3) as pool:runs=dict(zip(settings,pool.map(run,settings.values())))
(base/'results.json').write_text(json.dumps(runs,indent=1)+'\n')
