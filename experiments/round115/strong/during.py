"""Local, one-use launch sequencing on the assigned device.
GPU kernels and input manifests are the archived launchers' own.
"""
from pathlib import Path
from datetime import datetime,timezone
import subprocess,time,sys
p113=Path('../../round113/filtered')
p110=Path('../../round110/clockmatter')
def gate(p,h,m):
    limit=datetime(2026,12,13,h,m,tzinfo=timezone.utc)
    while datetime.now(timezone.utc)<limit:
        if p.exists():
            time.sleep(2)
            return
        time.sleep(35)
    raise TimeoutError(p)
if sys.argv[1]=='bond':
    gate(p113/'s500_95_-1.txt',20,42)
    with open('long.log','w') as f:subprocess.run(['python3','gpu.py','2'],stdout=f,stderr=f,check=True)
elif sys.argv[1]=='site':
    gate(p110/'weak_long_zero.txt',20,56)
    gate(p113/'s500_95_-1.txt',20,56)
    with (p113/'size.log').open('w') as f:subprocess.run(['python3','long.py','3'],cwd=p113,stdout=f,stderr=f,check=True)
