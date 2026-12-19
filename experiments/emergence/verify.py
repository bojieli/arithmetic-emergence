"""Rebuild simulation outputs from source only. Run with python3 verify.py."""
from pathlib import Path
import tempfile, concurrent.futures, shutil, subprocess,sys,json,math
root=Path(__file__).resolve().parent
def equal(a,b):
    if isinstance(a,dict):return a.keys()==b.keys() and all(equal(a[k],b[k]) for k in a)
    if isinstance(a,list):return len(a)==len(b) and all(equal(x,y) for x,y in zip(a,b))
    if type(a)==float:return math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-12)
    return a==b
with tempfile.TemporaryDirectory() as d:
    d=Path(d)
    for ext in ('*.py','*.cpp'):
        for p in root.rglob(ext):
            target=d/p.relative_to(root)
            target.parent.mkdir(exist_ok=True,parents=True)
            shutil.copyfile(p,target)
    def run(p):
        subprocess.run([sys.executable,p.name],cwd=p.parent,stdout=subprocess.DEVNULL,check=True)
        print('ran',p.relative_to(d),flush=True)
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        list(pool.map(run,[d/'audit.py',d/'feedback.py',*d.glob('*/*.py')]))
    for p in sorted([*root.rglob('*.json'),root/'balls.csv']):
        f=p.relative_to(root)
        if p.read_bytes()==(d/f).read_bytes():print(f,'identical')
        else:
            assert p.suffix=='.json' and equal(json.loads(p.read_text()),json.loads((d/f).read_text())), f
            print(f,'within tolerance')
