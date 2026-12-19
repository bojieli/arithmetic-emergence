import time,subprocess,os
from pathlib import Path
for i in range(2400):
 if Path('stop-monitor').exists():break
 print('sync',time.time(),flush=True)
 try:
  with open('snapshot.tmp','w') as f:subprocess.run(['../../round408/clocks/.venv/bin/python','score.py'],stdout=f,check=True)
  os.replace('snapshot.tmp','snapshot.txt')
  if Path("summary.csv").exists() and len(Path("summary.csv").read_text().splitlines())>=49:break
 except subprocess.SubprocessError as e:print(e,flush=True)
 time.sleep(60)
