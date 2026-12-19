import time,subprocess,os
from pathlib import Path
for i in range(288):
 if Path('stop-monitor').exists():break
 print('sync',time.time(),flush=True)
 try:
  with open('snapshot.tmp','w') as f:subprocess.run(["../../round408/clocks/.venv/bin/python","score.py"],stdout=f,check=True)
  os.replace('snapshot.tmp','snapshot.txt')
  if Path("snapshot.txt").read_text().startswith("220 of"):break
 except subprocess.SubprocessError as e:print(e,flush=True)
 time.sleep(60)
