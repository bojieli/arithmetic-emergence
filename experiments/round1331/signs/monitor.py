import subprocess,time,os
from pathlib import Path
for _ in range(600):
 with open('snapshot.tmp','w') as out:subprocess.run(['python3','score.py'],stdout=out,check=True)
 os.replace('snapshot.tmp','snapshot.txt')
 if Path('snapshot.txt').read_text().startswith('72 of 72'):break
 time.sleep(60)
