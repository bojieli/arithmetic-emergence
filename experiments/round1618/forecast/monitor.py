import time,subprocess,os
from pathlib import Path
for i in range(2400):
 if Path('stop-monitor').exists():break
 print('sync',time.time(),flush=True)
 try:
  with open('snapshot.tmp','w') as f:subprocess.run(['python3','score.py'],stdout=f,check=True)
  os.replace('snapshot.tmp','snapshot.txt')
  if len(list(Path("../../round1617/moment/results").glob('*/*.out')))>=24:break
 except subprocess.SubprocessError as e:print(e,flush=True)
 time.sleep(60)
