from pathlib import Path
import json,subprocess,base64,concurrent.futures
base=Path('../../round1526/scaling/results')
def sync(host):
 dest=Path('results')/host;dest.mkdir(exist_ok=True,parents=True)
 names=[f.stem[:-7] for f in (base/host).glob('*_0.0015.out')]
 names=[s for s in names if (base/host/(s+'_0.003.out')).exists() and not (dest/(s+'.json')).exists()]
 if not names:return
 code=f'names={names!r}\n'+Path('remote.py').read_text()
 cmd='cd /dev/shm/ae1526 && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
 result=json.loads(subprocess.check_output(['mier-connect','ssh',host,'--',cmd],timeout=600))
 for s in names:
  r=result[s]
  paths=[Path('../../round1466/reflection/results')/host/(s+'.out')]+[base/host/(s+suffix+'.out') for suffix in ['_0.003','_0.0015']]
  assert r['digests']==[json.loads(p.read_text())['sha256'] for p in paths]
  tmp=dest/(s+'.tmp');tmp.write_text(json.dumps(r));tmp.replace(dest/(s+'.json'))
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(sync,['cloudml','cloudml2','cloudml4','cloudml5']))
