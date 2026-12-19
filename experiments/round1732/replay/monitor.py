import time,subprocess,os
from pathlib import Path
for _ in range(1200):
 if Path('stop-monitor').exists():break
 try:
  with open('snapshot.tmp','w') as f:subprocess.run(['python3','audit.py'],check=True,stdout=f,timeout=600)
  os.replace('snapshot.tmp','snapshot.txt')
  if len(Path('snapshot.txt').read_text().splitlines())==32:break
 except subprocess.SubprocessError as e:print(e,flush=True)
 time.sleep(180)
