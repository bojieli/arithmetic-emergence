from pathlib import Path
import os,signal
base=Path('/public-tools/grid420')
for line in (base/'archive_R584/processes.txt').read_text().splitlines():
 pid,ppid,group,cmd=line.split(None,3)
 if not cmd.startswith(('./grid ','./gridf ')):continue
 p=Path('/proc')/pid
 if p.exists() and (p/'cwd').resolve()==base and os.getpgid(int(pid))==int(group) and (p/'cmdline').read_bytes().replace(b'\0',b' ').decode().strip()==cmd.strip():
  print(pid,cmd[:28])
  os.kill(int(pid),signal.SIGTERM)
