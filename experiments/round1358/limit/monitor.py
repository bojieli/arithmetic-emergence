from pathlib import Path
import subprocess,time,sys
for _ in range(1200):
 if Path('stop-monitor').exists():break
 with open('snapshot.tmp','w') as out:
  rc=subprocess.run([sys.executable,'score.py'],stdout=out).returncode
 if rc==0:
  Path('snapshot.tmp').replace('snapshot.txt')
  if '24 of 24 batches' in Path('snapshot.txt').read_text():break
 time.sleep(60)
