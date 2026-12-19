import base64,subprocess,concurrent.futures
from pathlib import Path
def run(h):
 def call(cmd):
  return subprocess.check_output(['mier-connect','ssh',h,'--','cd /dev/shm/ae1313 && '+cmd],timeout=60).decode()
 if call('sha256sum analyze.py').split()[0]!=next(l.split()[0] for l in Path('freeze.sha256').read_text().splitlines() if l.endswith(' analyze.py')):
  call('sha256sum -c freeze.sha256 --quiet && cp -n analyze.py analyze.initial.py && cp -n freeze.sha256 freeze.initial.sha256')
  for f in ['analyze.py','freeze.sha256']:
   data=base64.b64encode(Path(f).read_bytes()).decode()
   call(f'echo {data} | base64 -d >{f}.new && mv {f}.new {f}')
 print(h,call('sha256sum -c freeze.sha256 --quiet && for f in gpu*.pid; do pid=$(cat $f); if [ "$(readlink /proc/$pid/cwd)" != "$PWD" ];then echo $f; tail -1 ${f%.pid}.log;fi;done'))
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(run,['cloudml','cloudml2','cloudml4','cloudml5']))
