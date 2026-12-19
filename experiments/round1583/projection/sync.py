from pathlib import Path
import json,subprocess,base64,concurrent.futures
def sync(host):
 root=Path('../../round1566/unequal/results')/host
 dest=Path('results')/host;dest.mkdir(exist_ok=True,parents=True)
 names=[f.name for f in root.glob('*.out') if not (dest/f.name).exists()]
 if not names:return
 code=f'names={names!r}\n'+Path('remote.py').read_text()
 cmd='cd /dev/shm/ae1566 && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
 result=json.loads(subprocess.check_output(['mier-connect','ssh',host,'--',cmd],timeout=900))
 for n in names:
  tmp=dest/(n+'.tmp');tmp.write_text(json.dumps(result[n]));tmp.replace(dest/n)
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(sync,['cloudml','cloudml2','cloudml4','cloudml5']))
