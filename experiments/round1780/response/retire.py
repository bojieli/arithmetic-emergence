from pathlib import Path
import os,signal,time,re
def candidates():
 for p in Path('/proc').glob('[0-9]*'):
  try:
   d=(p/'cwd').resolve(strict=True)
   if not re.fullmatch('/dev/shm/ae[0-9]{4}',str(d)):continue
   n=int(d.name[2:])
   if not (1434<=n<=1764 or n==1778):continue
   cmd=(p/'cmdline').read_bytes().split(b'\0')
   if cmd[:2]==[b'python3',b'jobs.py'] and (d/('gpu'+cmd[2].decode()+'.pid')).read_text().strip()==p.name:yield n,1,p,d
   elif cmd[0] in (b'./coupling',b'./equilibrium') or cmd[:2]==[b'python3',b'analyze.py']:yield n,0,p,d
  except OSError:pass
for n,worker,p,d in sorted(candidates(),reverse=True):
 try:
  if (p/'cwd').samefile(d):
   os.kill(int(p.name),signal.SIGTERM)
   print(n,worker,p.name)
 except OSError:pass
time.sleep(3)
print('remaining',list(candidates()))
