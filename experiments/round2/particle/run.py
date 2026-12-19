"""Run with Python 3 and a C++17 compiler."""
from pathlib import Path
import json,subprocess,tempfile,statistics,os
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as directory:
    exe=Path(directory)/'wave'
    subprocess.run([os.getenv('CXX','c++'),'-O3','-std=c++17',str(root/'wave.cpp'),'-o',str(exe)],check=True)
    lines=subprocess.check_output([exe],text=True).splitlines()
modes=[]
runs={}
for line in lines:
    tag,*vals=line.split()
    vals=list(map(float,vals))
    if tag=='mode':
        modes.append(dict(zip(('order','V','residual','max_outside'),vals)))
        continue
    V,noise,*values=vals
    key=('free' if V==0 else 'tuned' if V==modes[-1]['V'] else 'detuned')+('_perturbed' if noise else '')
    runs.setdefault(key,dict(V=V,noise=noise,trace=[]))['trace'].append(dict(zip(('tick','center','max_outside','core','relative_error'),values)))
for key,r in runs.items():
    t=r['trace']
    assert len(t)==36
    r.update(mean_core_last12=statistics.mean(v['core'] for v in t[-12:]),
             min_abs_center=min(abs(v['center']) for v in t),
             max_outside=max(v['max_outside'] for v in t),
             max_relative_error=max(v['relative_error'] for v in t))
    print(key,{x:v for x,v in r.items() if x!='trace'})
    if key.startswith('tuned'):
        assert r['min_abs_center']>.42 and r['max_outside']<.32 and r['max_relative_error']<.051
print(modes)
assert all(a['residual']>b['residual'] for a,b in zip(modes,modes[1:]))
(root/'results.json').write_text(json.dumps(dict(modes=modes,runs=runs),indent=2)+'\n')
