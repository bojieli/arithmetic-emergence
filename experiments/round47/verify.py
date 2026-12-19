"""Reanalyze archived double precision GPU measurements and run CPU controls."""
import tempfile,subprocess,sys,shutil
from pathlib import Path
base=Path(__file__).resolve().parent
names='large duration horizon cone conecounter clock period carrier collective'.split()
for name in sys.argv[1:] or names:
 with tempfile.TemporaryDirectory() as tmp:
    d=Path(tmp)/'round47'/name
    if name=='carrier':
        dst=Path(tmp)/'round43/sameobject'
        dst.mkdir(parents=True)
        shutil.copy(base.parent/'round43/sameobject/results.json',dst)
    shutil.copytree(base/name,d,ignore=shutil.ignore_patterns('__pycache__','*.json'))
    if name=='cone':
        (d.parent/'duration').mkdir()
        shutil.copy(base/'duration/samples.txt',d.parent/'duration')
    for src,out in [('run.py','results.json')]+([('analyze_amp.py','amplitude.json'),('analyze_bit.py','binary.json')] if name=='carrier' else []):
        subprocess.run([sys.executable,src],cwd=d,check=True,stdout=subprocess.DEVNULL)
        assert (base/name/out).read_bytes()==(d/out).read_bytes(),(name,out)
    print(name,'identical',flush=True)
