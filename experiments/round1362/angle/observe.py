import time,subprocess,os
from pathlib import Path
for i in range(1200):
 if Path('stop-monitor').exists():break
 print('sync',time.time(),flush=True)
 try:
  subprocess.run(['python3','sync.py'],check=True,timeout=200)
  with open('onset.tmp','w') as f:subprocess.run(['python3','onset.py'],stdout=f,check=True)
  os.replace('onset.tmp','onset.txt')
  if '24 of 24 batches' in Path('onset.txt').read_text():break
 except subprocess.SubprocessError as e:print(e,flush=True)
 time.sleep(60)
