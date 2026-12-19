"""Local monitor. Refresh compact records on completion, skip partial traces."""
import sys,time,subprocess
from pathlib import Path
def check():
 proc=subprocess.run([sys.executable,'fetch.py'],capture_output=True,text=True)
 if proc.returncode:
    print(proc.stderr,flush=True);return False
 info=proc.stdout
 Path('progress.log').write_text(info)
 lines=info.strip().splitlines()[1:]
 done=sum(s.endswith(('archived','downloaded')) for s in lines)
 print(info.splitlines()[0],done,'/',len(lines),'|',' '.join(s.split()[-1] for s in lines if not s.endswith(('archived','downloaded'))),flush=True)
 if 'downloaded' in info or done==len(lines):
    print('\n'.join(s for s in lines if s.endswith('downloaded')),flush=True)
    proc=subprocess.run(['sh','replay.sh'],capture_output=True,text=True)
    if proc.returncode:print(proc.stderr,flush=True);return False
 return done==len(lines)
if __name__=='__main__':
 for _ in range(46):
    if check():break
    time.sleep(150)
