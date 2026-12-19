import time,subprocess,os
from pathlib import Path
for i in range(288):
 if Path('stop-monitor').exists():break
 print('sync',time.time(),flush=True)
 try:
  with open('paired.tmp','w') as f:subprocess.run(['python3','paired.py'],stdout=f,check=True)
  os.replace('paired.tmp','paired.txt')
  if "288 of 288 paired" in Path("paired.txt").read_text():break
 except subprocess.SubprocessError as e:print(e,flush=True)
 time.sleep(60)
