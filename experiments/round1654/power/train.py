import json,base64,subprocess
from pathlib import Path
f=next(Path('../../round1642/amplitude/results/cloudml').glob('*_4401.out'))
s=Path('base.py').read_text()
code=s+f'print(json.dumps(sample({f.name!r},True)))'
cmd='cd /dev/shm/ae1642 && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
digest,model=json.loads(subprocess.check_output(['mier-connect','ssh','cloudml','--',cmd]))
assert digest==json.loads(f.read_text())['sha256']
print(model)
Path('remote.py').write_text(s+'model='+repr(model)+'\nprint(json.dumps({n:sample(n) for n in names},allow_nan=False))\n')
