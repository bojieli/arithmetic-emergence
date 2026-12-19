"""Recreate frozen free predictions in a temporary directory and compare clock values."""
import runpy,shutil,tempfile,json,sys,hashlib
from pathlib import Path
study=Path(__file__).resolve().parent
for line in (study/'forecast.sha256').read_text().splitlines():
    h,p=line.split()
    assert hashlib.sha256((study/p).read_bytes()).hexdigest()==h
go=runpy.run_path(str(study/'run.py'))['run']
def compare(x,y):
    if isinstance(x,dict):
        assert x.keys()==y.keys()
        return max((compare(v,y[k])for k,v in x.items()),default=0.)
    if isinstance(x,list):
        assert len(x)==len(y)
        return max((compare(a,b)for a,b in zip(x,y)),default=0.)
    if type(x)==float:return abs(x-y)
    assert x==y
    return 0.
with tempfile.TemporaryDirectory()as folder:
    dest=Path(folder)
    shutil.copy(study/'continuum.cpp',dest)
    go.__globals__['path']=dest
    go()
    for new in sorted(dest.glob('*.json')):
        x=json.loads(new.read_text())
        y=json.loads((study/new.name).read_text())
        for n in x:
            x[n].pop('pilot',None);y[n].pop('pilot',None)
        err=compare(x,y);assert err<1.e-7
        print('verified',new.name,err)
