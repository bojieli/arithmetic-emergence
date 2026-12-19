from pathlib import Path
import subprocess,time,os
for _ in range(80):
 with open('snapshot.tmp','w') as f:subprocess.run(['../../round408/clocks/.venv/bin/python','bound.py'],stdout=f,check=True)
 os.replace('snapshot.tmp','snapshot.txt')
 if len(Path('snapshot.txt').read_text().splitlines())==9:break
 time.sleep(20)
