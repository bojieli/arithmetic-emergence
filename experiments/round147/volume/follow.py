"""Original reservation schedule only. Use replay.md for fresh execution."""
import sys,time,subprocess
from datetime import datetime,timezone
from pathlib import Path
from design import jobs
def remain():
    return (datetime(2026,12,14,0,30,tzinfo=timezone.utc)-datetime.now(timezone.utc)).total_seconds()
def launch(script,args,folder='.'):
    subprocess.run([sys.executable,script,*args],cwd=folder,check=True)
while not all(Path(k+'.txt').exists() for k in jobs(9)):
    if remain()<1800:raise SystemExit('primary exceeded reserve')
    time.sleep(30)
time.sleep(5)
launch('run.py',[])
for j,cost in [(2,45),(3,330),(4,1650),(5,875)]:
    if remain()<cost+150:
        print(j,'reserve exhausted',remain(),flush=True)
        continue
    print(j,'begin',remain(),flush=True)
    launch('gpu.py',['z'+str(j)])
    launch('run.py',[])
    launch('gpu.py',['a'+str(j)])
    launch('run.py',[])
for j,cost in [(0,475),(1,265)]:
    if remain()<cost+150:
        print(j,'positive reserve exhausted',remain(),flush=True)
        break
    print(j,'positive begin',remain(),flush=True)
    launch('submit.py',['z'+str(j)],'positive')
    launch('score.py',[],'positive')
    launch('submit.py',['a'+str(j)],'positive')
    launch('score.py',[],'positive')
