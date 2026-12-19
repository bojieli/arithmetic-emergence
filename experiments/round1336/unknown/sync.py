from pathlib import Path
import subprocess,base64,json,concurrent.futures
def sync(host):
 for run,folder,stop in [('1329','persistence',7500),('1335','double',15000)]:
  d=Path('results')/run/host;d.mkdir(exist_ok=True,parents=True)
  root=Path(f'../../round{run}/{folder}/results')/host
  names=sorted([p.name for p in root.glob('*.out') if not (d/p.name).exists()])[:4]
  if not names:continue
  code='names='+repr(names)+'\nstop='+str(stop)+'\n'+Path('fit.py').read_text()+Path('remote.py').read_text()
  cmd=f'cd /dev/shm/ae{run} && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3'
  out=json.loads(subprocess.check_output(['mier-connect','ssh',host,'--',cmd],timeout=180))
  assert sorted(out)==names
  for name,(digest,rows) in out.items():
   assert digest==json.loads((root/name).read_text())['sha256']
   tmp=d/(name+'.tmp');tmp.write_text(json.dumps(rows));tmp.replace(d/name)
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(sync,['cloudml','cloudml2','cloudml4','cloudml5']))
