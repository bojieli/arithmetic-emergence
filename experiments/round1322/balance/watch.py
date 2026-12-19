import subprocess,time,os
from pathlib import Path
for _ in range(100):
 with open('snapshot.tmp','w') as f:subprocess.run(['../../round408/clocks/.venv/bin/python','score.py'],stdout=f,check=True)
 os.replace('snapshot.tmp','snapshot.txt')
 if 'complete 6 of 6' in Path('snapshot.txt').read_text():break
 time.sleep(20)
