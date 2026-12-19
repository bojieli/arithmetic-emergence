import time,subprocess,os
from pathlib import Path
for i in range(1200):
 if Path('stop-monitor').exists():break
 print('sync',time.time(),flush=True)
 try:
  subprocess.run(['python3','fetch.py'],check=True,timeout=200)
  with open('snapshot.tmp','w') as f:subprocess.run(['python3','score.py'],stdout=f,check=True)
  os.replace('snapshot.tmp','snapshot.txt')
  if len(list(Path('results').glob('*/*.out')))>=24 and 'prefix checks 1920 ' in Path('snapshot.txt').read_text():break
 except subprocess.SubprocessError as e:print(e,flush=True)
 time.sleep(60)
