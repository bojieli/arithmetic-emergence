import subprocess,time,os
from pathlib import Path
for _ in range(1200):
 if Path('stop-monitor').exists():break
 with open('snapshot.tmp','w') as f:r=subprocess.run(['python3','score.py'],stdout=f)
 if not r.returncode:
  os.replace('snapshot.tmp','snapshot.txt')
  if '12 of 12 pairs' in Path('snapshot.txt').read_text():break
 time.sleep(60)
