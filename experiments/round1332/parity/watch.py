import subprocess,time,os
from pathlib import Path
for _ in range(100):
 with open('measurements.tmp','w') as f:subprocess.run(['../../round408/clocks/.venv/bin/python','score.py'],stdout=f,check=True)
 os.replace('measurements.tmp','measurements.txt')
 if 'complete 6 of 6' in Path('measurements.txt').read_text():break
 time.sleep(20)
