"""Rescore a panel once at each named data milestone with one low-priority CPU."""
import os,time,sys,subprocess
from pathlib import Path
from datetime import datetime,timezone
deadline=datetime(2026,12,14,6,25,tzinfo=timezone.utc)
def ready(files):
    while datetime.now(timezone.utc)<deadline:
        if all(Path(p).exists()for p in files)and os.getloadavg()[0]<25:return True
        time.sleep(45)
    return False
def execute(seq,log,folder='.'):
    with open(log,'w')as f:subprocess.run(seq,check=True,stdout=f,cwd=folder)
def panel(key):
    execute(['sh','panel.sh',key],key+'.log')
    execute([sys.executable,'validate.py',key],key+'-control.log','linear')
    print(key,datetime.now(timezone.utc),flush=True)
if __name__=='__main__':
    for key,terminal in [('d6L36','shiftp125'),('d8L26','boostp350'),('d8L26','shiftp125'),('d4L36','shiftp125'),('d6L26','shiftp125')]:
        if ready([key+terminal+'g32.bin',key+'restp0g32.bin']):panel(key)
    for key in ('d6L36','d8L26','d4L36','d6L26'):
        if ready([key+'shiftp425g32.bin',key+'boostp425g32.bin']):panel(key)
    for key in ('d6L36','d4L36','d8L26','d6L26'):
        if ready(['profiles/'+x+'/'+key+'boostp125g32.bin'for x in 'BC']):
            execute([sys.executable,'score.py',key],'profiles/'+key+'.log','profiles')
            execute([sys.executable,'reduce.py',key],'profiles/'+key+'-package.log','profiles')
            print(key,'profiles',datetime.now(timezone.utc),flush=True)
