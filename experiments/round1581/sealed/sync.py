from pathlib import Path
import subprocess,base64,json,concurrent.futures,hashlib
def sealed(name):
 _,h,d,angle,_,_=map(float,Path(name).stem.split('_'))
 for e in [0,.006]:
  p=Path('forecasts')/f'{h}_{d}_{int(angle)//4}_{e}.bin'
  s=p.with_suffix('.sha256')
  if not s.exists():return False
  assert hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p)+'\n'==s.read_text()
 return True
def sync(host):
 d=Path('results')/host;d.mkdir(exist_ok=True,parents=True)
 root=Path('../../round1582/complement/results')/host
 names=sorted(p.name for p in root.glob('*.out') if not (d/p.name).exists() and sealed(p.name))
 if not names:return
 code='names='+repr(names)+'\n'+Path('remote.py').read_text()
 cmd='cd /dev/shm/ae1582 && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
 out=json.loads(subprocess.check_output(['mier-connect','ssh',host,'--',cmd],timeout=150))
 assert sorted(out)==names
 for name,(digest,rows) in out.items():
  assert digest==json.loads((root/name).read_text())['sha256']
  tmp=d/(name+'.tmp');tmp.write_text(json.dumps(rows));tmp.replace(d/name)
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(sync,['cloudml','cloudml2','cloudml4','cloudml5']))
