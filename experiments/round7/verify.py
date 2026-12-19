from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,shutil,sys,concurrent.futures,math,json
root=Path(__file__).resolve().parent
def same(x,y):
    if isinstance(x,list):return len(x)==len(y) and all(same(a,b) for a,b in zip(x,y))
    if isinstance(x,dict):return x.keys()==y.keys() and all(same(x[k],y[k]) for k in x)
    if isinstance(x,float):return math.isclose(x,y,rel_tol=1e-10,abs_tol=1e-12)
    return x==y
def check(script):
    with TemporaryDirectory() as d:
        d=Path(d)/script.parent.name
        d.mkdir()
        if d.name in ('blind','prediction'):
            dep='order' if d.name=='blind' else 'returns'
            (d.parent/dep).mkdir()
            shutil.copy(root/dep/'run.py',d.parent/dep)
        for p in script.parent.iterdir():
            if p.suffix in ('.cpp','.py','.h'):shutil.copy(p,d)
        subprocess.run([sys.executable,'run.py'],cwd=d,stdout=subprocess.DEVNULL,check=True)
        a,b=script.parent/'results.json',Path(d)/'results.json'
        assert same(json.loads(a.read_text()),json.loads(b.read_text())),script
        return script.parent.name+' '+('identical' if a.read_bytes()==b.read_bytes() else 'within tolerance')
required=set('ambiguity arithmetic blind breather clocks combined core dimension folds kink locality order prediction reciprocal reduction returns scattering source waves'.split())
assert {p.parent.name for p in root.glob('*/run.py')}==required
with concurrent.futures.ThreadPoolExecutor(3) as pool:
    for s in pool.map(check,sorted(root.glob('*/run.py'))):print(s,flush=True)
