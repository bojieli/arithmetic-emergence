from pathlib import Path
import os,signal,subprocess,shutil,time
base=Path('/public-tools/grid420')
os.chdir(base)
dest=base/'archive_R584'
dest.mkdir()
groups={41835,41890,44522,45397,45603,56792}
def processes():
    output=subprocess.check_output(['ps','-eo','pid=,ppid=,pgid=,args='],text=True)
    found={}
    for line in output.splitlines():
        pid,ppid,group,cmd=line.split(None,3)
        if int(group) not in groups:continue
        assert Path('/proc/'+pid+'/cwd').resolve()==base,line
        assert cmd.startswith(('/bin/bash ./','./grid ','./gridf ','./lift ','sleep 300')),line
        found[int(pid)]=line
    return found
p=processes()
assert all(any(name in cmd for cmd in p.values()) for name in ['q2b.sh','q4b.sh','chain.sh'])
(dest/'processes.txt').write_text('\n'.join(p.values()))
for pid in sorted(p):
    if '/bin/bash' in p[pid]:os.kill(pid,signal.SIGTERM)
time.sleep(.3)
for pid,line in processes().items():
    if pid in p and line==p[pid]:os.kill(pid,signal.SIGTERM)
time.sleep(1)
for pat in ('*.sh','*.txt','*.log'):
    for f in base.glob(pat):shutil.copy2(f,dest/f.name)
print('saved at',dest,'files',len(list(dest.iterdir())),'remaining',processes())
