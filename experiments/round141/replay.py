import sys,subprocess,hashlib
from pathlib import Path
root=Path(__file__).resolve().parents[1]
for study in ['140/imprint','140/modal','140/localpath','141/modal','141/local','141/precision']:
 d=root/('round'+study)
 sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
 saved={f:sha(f) for f in d.glob('*.json')}
 if '--full' in sys.argv:commands=[['sh','replay.sh']]
 elif study=='140/modal':commands=[['python3','analyze.py'],['python3','sensitivity.py'],['shasum','-a','256','-c','replay.sha256']]
 else:commands=[['sh','replay.sh','scores'if study=='141/modal'else '--score']]
 for c in commands:subprocess.run(c,cwd=d,stdout=subprocess.DEVNULL,check=True)
 for f,v in saved.items():assert sha(f)==v,f
 print(study,'verified','full'if '--full' in sys.argv else 'from saved trajectories',flush=True)
