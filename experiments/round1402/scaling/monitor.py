import subprocess,time,os
from pathlib import Path
for _ in range(1200):
 if Path('stop-monitor').exists():break
 with open('snapshot.tmp','w') as f:r=subprocess.run(['python3','score.py'],stdout=f)
 if not r.returncode:
  os.replace('snapshot.tmp','snapshot.txt')
  if '54 of 54 cases' in Path('snapshot.txt').read_text() and '24 of 24 batches' in Path('../../round1361/onset/snapshot.txt').read_text():break
 time.sleep(60)
