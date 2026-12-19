from pathlib import Path
import subprocess,base64,json,concurrent.futures,sys
def sync(host):
 d=Path('results')/host;d.mkdir(exist_ok=True,parents=True)
 root=Path('../../round1298/weak/results')/host
 names=sorted([p.name for p in root.glob('*.out') if not (d/p.name).exists()])
 if 'pilot' in sys.argv:names=[x for x in names if x.endswith('_108.out')]
 if not names:return
 code='names='+repr(names)+'\n'+Path('estimator.py').read_text()+Path('measure.py').read_text()+Path('remote.py').read_text()
 cmd='cd /dev/shm/ae1298 && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
 out=json.loads(subprocess.check_output(['mier-connect','ssh',host,'--',cmd],timeout=150))
 assert sorted(out)==names
 for name,(digest,rows) in out.items():
  assert digest==json.loads((root/name).read_text())['sha256']
  (d/name).write_text(json.dumps(rows))
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(sync,['cloudml','cloudml2','cloudml4','cloudml5']))
