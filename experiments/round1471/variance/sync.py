from pathlib import Path
import base64,concurrent.futures,subprocess,json
def sync(host):
 root=Path('../../round1443/quartic/results')/host
 dest=Path('results')/host
 dest.mkdir(exist_ok=True,parents=True)
 for p in sorted(root.glob('*_478_1_*.out')):
  q=p.with_name(p.name.replace('_478_1_','_478_2_'))
  if (dest/p.name).exists() or not q.exists():continue
  names=[p.name,q.name]
  hashes={f.name:json.loads(f.read_text())['sha256'] for f in [p,q]}
  files={n:h for h,n in (l.split() for l in Path('inputs.sha256').read_text().splitlines()) if n.endswith(('.json','.py')) and n not in ['jobs.py','score.py']}
  code=f'names={names!r}\nhashes={hashes!r}\nfiles={files!r}\n'+Path('remote.py').read_text()
  cmd='cd /dev/shm/ae1443 && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
  result=json.loads(subprocess.check_output(['mier-connect','ssh',host,'--',cmd],timeout=120))
  (dest/p.name).write_text(json.dumps(result))
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(sync,['cloudml','cloudml2','cloudml4','cloudml5']))
