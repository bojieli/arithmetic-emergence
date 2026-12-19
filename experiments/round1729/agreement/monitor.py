from pathlib import Path
import subprocess,time,os
for _ in range(1200):
 if Path('stop-monitor').exists():break
 try:
  subprocess.run(['../../round408/clocks/.venv/bin/python','audit.py'],check=True,timeout=900)
  with open('snapshot.tmp','w') as f:subprocess.run(['python3','score.py'],stdout=f,check=True)
  os.replace('snapshot.tmp','snapshot.txt')
  if len(list(Path('.').glob('1*.json')))==15:
   import json
   if all(len(json.loads(f.read_text())['files'])==8 for f in Path('.').glob('1*.json')):break
 except subprocess.SubprocessError as e:print(e,flush=True)
 time.sleep(150)
