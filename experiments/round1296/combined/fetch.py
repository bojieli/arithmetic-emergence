import sys;sys.path.pop(0)
import subprocess,concurrent.futures,base64,tarfile,io,pathlib,sys
def fetch(h):
 d=pathlib.Path('results')/h
 import re
 import gzip,os
 skip=base64.b64encode(gzip.compress(('\n'.join(f.name for f in d.glob('*.out') if re.fullmatch('[-0-9._]+out',f.name))+'\n').encode())).decode()
 cmd="cd /dev/shm/ae1296 && if ! ls *.out >/dev/null 2>&1; then tar czf - *.log | base64 -w0; else echo "+skip+" | base64 -d | gzip -dc | tar czf - -X - *.out *.log | base64 -w0; fi"
 z=subprocess.check_output(['mier-connect','ssh',h,'--',cmd],timeout=150)
 raw=base64.b64decode(max(z.splitlines(),key=len),validate=True)
 d=pathlib.Path('results')/h;d.mkdir(exist_ok=True,parents=True)
 with tarfile.open(fileobj=io.BytesIO(raw)) as a:
  for f in a:
   assert f.isfile() and '/' not in f.name and f.name.endswith(('.out','.log'))
   tmp=d/(f.name+str(os.getpid())+".tmp");tmp.write_bytes(a.extractfile(f).read());tmp.replace(d/f.name)
 print(h,len(list(d.glob('*.out'))),flush=True)
with concurrent.futures.ThreadPoolExecutor(4) as p:list(p.map(fetch,['cloudml','cloudml2','cloudml4','cloudml5']))

subprocess.run(['python3','controls.py'],check=True)
