import os,sys,subprocess,time
from datetime import datetime,timezone
from pathlib import Path
def remain():return (datetime(2026,12,14,0,30,tzinfo=timezone.utc)-datetime.now(timezone.utc)).total_seconds()
while remain()>315:
    try:os.kill(int(sys.argv[1]),0)
    except ProcessLookupError:break
    time.sleep(20)
if remain()<315:raise SystemExit('reserve exhausted')
assert not any(Path('..').glob('*.part')) and not any(Path('../positive').glob('*.part'))
for j in (0,1):
    if remain()<315:
        print('reserve exhausted before',j);break
    for mode in ('z','a'):
        print(mode,j,remain(),flush=True)
        subprocess.run([sys.executable,'submit.py',mode+str(j)],check=True)
        subprocess.run([sys.executable,'score.py'],check=True)
