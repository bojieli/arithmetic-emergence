from refine import small
from settings import *
import sys,shutil,hashlib,gzip
def part(path,start,end):
    t=Path(path).read_text();return t[t.index(start):t.index(end)]
source='''from math import *
from cmath import exp,phase
from pathlib import Path
from statistics import fmean
from bisect import bisect_left
from random import Random
from hashlib import sha256
from functools import lru_cache
import tempfile,json,gzip,os,sys
'''
source+=part('../design.py','K0=','def config')
source+=part('../trial.py','def leg','def bes')
source+=part('../settings.py','cut=tau/5','points=leg')
source+=part('../run.py','def line','def scores')
source+=part('inspect_local.py','beta=','def evaluate')
source+=part('phasecheck.py','def gain','def score')
source+=part('variation.py','T=[','def check_set')
source+=part('covector.py','def channel','def assess')
source+=part('noise.py','@lru_cache',"if __name__")
source+=Path('offline.inc').read_text()
folder=Path('../'+sys.argv[1])
folder.mkdir(exist_ok=True)
for p in ('noise.md','variation.md','covector.md','phase.md','protocol.md','nonlinear.md','recipe.json'):
    shutil.copy(p,folder/p)
shutil.copy('../protocol.md',folder/'primary.md')
(folder/'verify.py').write_text(source)
(folder/'replay.sh').write_text('#!/bin/sh\nset -eu\npython3 verify.py "$@"\n')
records={};cases={}
for label in sys.argv[2:]:
    for n,c in (jobs(4)if label=='free' else jobs(0) if label=='coarse'else small(4)).items():
        if label in ('active','coarse') and not c['gamma']:continue
        if c['velocity']not in (0.,.2,.35):continue
        cases[n]=c
        if label=='free':
            records[n+'.probe']=Path(n+'.probe').read_text()
            raw=json.loads(Path(n+'.spheres').read_text())
            assert len(raw)==100
            records[n+'.spheres']=json.dumps({t:z['complex']for t,z in raw.items()})
        else:
            samples=Path(n+'.txt').read_text().splitlines()
            records[n+'.txt']=''.join(t+'\n'for t in samples if t.startswith('L '))
(folder/'data.gz').write_bytes(gzip.compress(json.dumps(records).encode(),mtime=0))
(folder/'cases.json').write_text(json.dumps(cases,indent=1)+'\n')
files=sorted(p for p in folder.iterdir()if p.is_file()and p.name not in ('README.md','results.json','noise.json','archive.sha256'))
(folder/'archive.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n'for p in files))
