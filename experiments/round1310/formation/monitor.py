import time,subprocess,os
from pathlib import Path
for i in range(288):
 if Path('stop-monitor').exists():break
 print('sync',time.time(),flush=True)
 try:
  subprocess.run(['python3','sync.py'],check=True,timeout=200)
  with open('snapshot.tmp','w') as f:subprocess.run(['../../round408/clocks/.venv/bin/python','score.py'],stdout=f,check=True)
  os.replace('snapshot.tmp','snapshot.txt')
  if '288 of 288 batches' in Path('snapshot.txt').read_text():break
 except subprocess.SubprocessError as e:print(e,flush=True)
 time.sleep(60)
