import subprocess,base64,json
from pathlib import Path
s=Path('remote.py').read_text().replace("json.loads(Path(name).read_text())['rows']","records")
test="""from pathlib import Path
import sys
names=['/dev/shm/ae1349/1.75_1_0.125_576_1_145.raw']
expected=Path('/dev/shm/ae1607/analyze.py').read_text().split('hexdigest()=="')[1].split('"')[0]
exec(Path('analyze.py').read_text().split('digest,rows=run')[0])
digest,records=run(names[0])
"""
cmd='cd /dev/shm/ae1607 && echo '+base64.b64encode((test+s).encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
r=subprocess.run(['mier-connect','ssh','cloudml','--',cmd],capture_output=True)
print(r.stderr.decode()[:600])
r.check_returncode() if not r.returncode else exit(1)
rows=next(iter(json.loads(r.stdout).values()))[1]
assert len(rows)==10
print([(x['label'],x['arm'],x['valid']) for x in rows])
