from pathlib import Path
import json,subprocess,base64,concurrent.futures
def sync(item):
 run,folder,host,tag=item
 root=Path(f'../../round{run}/{folder}/results')/host
 dest=Path('results')/run/host;dest.mkdir(exist_ok=True,parents=True)
 for f in sorted(root.glob(tag)):
  out=dest/f.name
  if out.exists():continue
  code=f'training={run!="1434"}\nnames={[f.name]!r}\n'+Path('remote.py').read_text()
  cmd=f'cd /dev/shm/ae{run} && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
  digest,buf=json.loads(subprocess.check_output(['mier-connect','ssh',host,'--',cmd],timeout=150))[f.name]
  assert digest==json.loads(f.read_text())['sha256']
  tmp=out.with_suffix('.tmp');tmp.write_bytes(base64.b64decode(buf,validate=True));tmp.replace(out)
jobs=[('1392','frozen','cloudml','1.75_1_0.125_1_1_3001.out'),('1343','twice','cloudml','1.75_0.5_0.0625_1_1_145.out')]
jobs.extend(('1434','spatial',h,'*.out') for h in ['cloudml','cloudml2','cloudml4','cloudml5'])
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(sync,jobs))
