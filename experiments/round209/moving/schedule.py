from datetime import datetime,timezone
from pathlib import Path
import subprocess,time,sys
from settings import jobs
def remain():return (datetime(2026,12,14,3,25,tzinfo=timezone.utc)-datetime.now(timezone.utc)).total_seconds()
while not Path('../../round147/volume/duration/larger.json').exists() or 'wideg32'not in Path('../../round147/volume/duration/larger.json').read_text():
    if remain()<10200:raise SystemExit('prior volume handover incomplete')
    time.sleep(12)
for j,estimate in ((0,950),(1,2100),(2,760),(3,1680)):
    if remain()<estimate+180:break
    for mode in ('z','a'):
        print(mode,j,remain(),flush=True)
        if mode=='z':
            assert all(Path(k+'.ball').exists()for k,c in jobs(j).items() if not c['gamma'])
        subprocess.run([sys.executable,'submit.py',mode+str(j)],check=True)
        subprocess.run([sys.executable,'run.py'],check=True)
