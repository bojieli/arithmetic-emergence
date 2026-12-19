import base64,subprocess,concurrent.futures,hashlib
from pathlib import Path
def deploy(host):
 cmd='set -eu; cd /dev/shm/ae1526; sha256sum -c freeze.sha256 --quiet; test -z "$(find . -maxdepth 1 -name \'*.binary\' -o -name \'*.raw\' -o -name \'*.out\')"; '
 for name in ['analyze.py','score.py','freeze.sha256']:
  p=Path(name)
  code=base64.b64encode(p.read_bytes()).decode()
  old=hashlib.sha256((Path('initial')/name).read_bytes()).hexdigest()
  new=hashlib.sha256(p.read_bytes()).hexdigest()
  cmd+=f'echo "{old}  {name}" | sha256sum -c --quiet; echo {code} |base64 -d > {name}.next; echo "{new}  {name}.next" | sha256sum -c --quiet; '
 cmd+='for f in analyze.py score.py freeze.sha256;do cp "$f" "$f.initial";mv "$f.next" "$f";done;sha256sum -c freeze.sha256 --quiet'
 subprocess.run(['mier-connect','ssh',host,'--',cmd],check=True)
 print(host,'verified')
with concurrent.futures.ThreadPoolExecutor(4) as p:list(p.map(deploy,['cloudml','cloudml2','cloudml4','cloudml5']))
