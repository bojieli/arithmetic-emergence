from pathlib import Path
import hashlib,shutil
r=Path('../../../round209/moving')
f=Path('portable')
f.mkdir(exist_ok=True)
for k in ('design.py','settings.py','eig.py','free.py','recipe.json','local/local.cpp','local/register.md','local/protocol.md'):
    shutil.copy(r/k,f/Path(k).name)
for k in ('acoustic.md','tapered.md','decompose.py','continuum.cpp'):shutil.copy(k,f/k)
shutil.copy('decomposition.json',f/'expected.json')
shutil.copy('protocol.md',f/'torus.md')
def part(p,a,b):
    t=p.read_text();return t[t.index(a):t.index(b)]
(f/'trial.py').write_text('from math import pi,cos\n'+part(r/'trial.py','def leg','def bes'))
(f/'detector.py').write_text('''from settings import *
from bisect import bisect_left
from math import floor
from cmath import phase
'''+part(r/'local/inspect_local.py','beta=','def extract')+part(r/'local/register.py','def raw_pair','def scan')+part(r/'blind/data.py','def library_at','def origin_weights'))
s=Path('run.py').read_text()
s=s[:s.index('sys.path.insert')]+'''from settings import *
from detector import *
from free import bands
import time
base=path=Path.cwd()
'''+part(Path('../shared.py'),'def panel','z307=')+part(Path('../dispatch.py'),'def batches','def launch')+part(Path('../scorepanel.py'),'def groupings','def evaluate')+s[s.index('@lru_cache'):]
s=s.replace("blind.parent/'local/local.cpp'","path/'local.cpp'")
s=s[:s.index('        if model==lattice')]+s[s.index('        if not c['):]
s=s.replace('while os.getloadavg()[0]>25:time.sleep(15)','').replace('while os.getloadavg()[0]>25:time.sleep(20)','')
(f/'run.py').write_text(s)
for k in ('tapered.py','acoustic.py'):
    s=Path(k).read_text().replace("blind.parent/'local/local.cpp'","path/'local.cpp'").replace('while os.getloadavg()[0]>25:time.sleep(15)','')
    (f/k).write_text(s)
(f/'replay.sh').write_text('''#!/bin/sh
set -eu
python3 check.py files
python3 run.py
python3 acoustic.py
python3 tapered.py
python3 decompose.py
python3 check.py results
''')
(f/'check.py').write_text('''from pathlib import Path
import hashlib,json,sys
def compare(a,b):
    if isinstance(a,dict):
        assert a.keys()==b.keys()
        for k in a:compare(a[k],b[k])
    elif isinstance(a,list):
        assert len(a)==len(b)
        for x,y in zip(a,b):compare(x,y)
    elif type(a)==float:assert abs(a-b)<1e-7,(a,b)
    else:assert a==b
if sys.argv[1]=='files':
    for line in Path('archive.sha256').read_text().splitlines():
        h,p=line.split()
        assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h,p
else:
    compare(json.loads(Path('decomposition.json').read_text()),json.loads(Path('expected.json').read_text()))
    print('All decomposition statistics agree')
''')
files=sorted(p for p in f.iterdir()if p.suffix in ('.cpp','.py','.sh','.md')or p.name in ('expected.json','recipe.json'))
(f/'archive.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n'for p in files))
