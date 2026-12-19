from settings import *
import gzip,hashlib,sys,shutil
folder=Path(sys.argv[1]if len(sys.argv)>1 else 'release')
folder.mkdir(exist_ok=True)
for src in ('theory.md','protocol.md','observer.py','design.py','local/phase.md','local/protocol.md','local/enclosure.md'):
    shutil.copy(src,folder/('local.md'if src=='local/protocol.md'else Path(src).name))
p=folder/'theory.md'
p.write_text(p.read_text().replace('(local/protocol.md)','(local.md)').replace('[transport.py](transport.py)','The full-study script `transport.py`'))
a='''from design import *
from observer import read,compare
from bisect import bisect_left
from cmath import phase
from statistics import fmean
from math import floor,remainder
'''
def extract(p,start,end):
    t=Path(p).read_text()
    return t[t.index(start):t.index(end)]
a+=extract('run.py','def line','def scores')
a+=extract('local/inspect_local.py','beta=','def evaluate')
a+=extract('local/phasecheck.py','def gain','def score')
a+=Path('bundle.inc').read_text()
(folder/'verify.py').write_text(a)
raw={};cases={}
for j in (0,4):
    for n,c in jobs(j).items():
        if j==4 and c['velocity'] not in (0,.2) and folder.name=='release':continue
        files=['.txt'] if j==0 else ['.spec','.probe','.spheres']
        cases[n]=c
        for ext in files:
            p=(Path('local')if ext in ('.probe','.spheres')else Path('.'))/(n+ext)
            raw[n+ext]=p.read_text()
            if ext=='.spheres':assert len(json.loads(raw[n+ext]))==100
(folder/'data.gz').write_bytes(gzip.compress(json.dumps(raw).encode(),mtime=0))
(folder/'cases.json').write_text(json.dumps(cases,indent=1)+'\n')
files=sorted(p for p in folder.iterdir()if p.name not in ('README.md','results.json','archive.sha256')and p.is_file())
(folder/'archive.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in files))
