from pathlib import Path
import json,subprocess,base64,concurrent.futures
def sync(item):
 run,folder,host,tag,rep=item
 root=Path(f'../../round{run}/{folder}/results')/host
 dest=Path('results')/str(rep)/host;dest.mkdir(exist_ok=True,parents=True)
 for f in sorted(root.glob(tag)):
  out=dest/f.name
  if out.exists():continue
  code=f'rep={rep}\ntraining={run!="1434"}\nnames={[f.name]!r}\n'+Path('remote.py').read_text()
  cmd=f'cd /dev/shm/ae{run} && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
  digest,buf=json.loads(subprocess.check_output(['mier-connect','ssh',host,'--',cmd],timeout=150))[f.name]
  assert digest==json.loads(f.read_text())['sha256']
  encoded,meta=buf;out.with_suffix(".json").write_text(json.dumps(meta));buf=encoded;tmp=out.with_suffix('.tmp');tmp.write_bytes(base64.b64decode(buf,validate=True));tmp.replace(out)
jobs=[('1434','spatial',h,'1.75_0.6666666666666666_*.out',rep) for rep in range(1,5) for h in ['cloudml','cloudml2','cloudml4','cloudml5']]
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(sync,jobs))
