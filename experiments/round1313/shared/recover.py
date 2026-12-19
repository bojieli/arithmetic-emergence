from pathlib import Path
import os,time,sys
assert sys.argv[1:]==['4','8']
base=Path('/dev/shm/ae1328')
pid=int((base/'gpu4.pid').read_text())
while True:
 try:
  if not Path(f'/proc/{pid}/cwd').samefile(base):break
 except FileNotFoundError:break
 time.sleep(2)
os.execv(sys.executable,[sys.executable,'jobs.py','4','8'])
