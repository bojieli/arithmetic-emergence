from pathlib import Path
import json,subprocess,base64,concurrent.futures
def sync(job):
 host,run,folder=job
 root=Path(f'../../round{run}/{folder}/results')/host
 dest=Path('results')/run/host;dest.mkdir(exist_ok=True,parents=True)
 candidates=sorted(f.name for f in root.glob('*.out') if not (dest/f.name).exists())
 names=[]
 for n in candidates:
  g=Path('../../round1567/weak')/dest/n
  if not g.exists():continue
  row,=json.loads(g.read_text())
  if row['old'] or not row['accepted']:
   (dest/n).write_text('[]')
  else:names.append(n)
 if not names:return
 code=f'names={names!r}\n'+''.join(Path(n+'.py').read_text() for n in ['setup','refit','remote'])
 cmd=f'cd /dev/shm/ae{run} && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
 result=json.loads(subprocess.check_output(['mier-connect','ssh',host,'--',cmd],timeout=900))
 for name in names:
  digest,measurements=result[name]
  assert digest==json.loads((root/name).read_text())['sha256']
  tmp=dest/(name+'.tmp');tmp.write_text(json.dumps(measurements));tmp.replace(dest/name)
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(sync,[(h,r,f) for h in ['cloudml','cloudml2','cloudml4','cloudml5'] for r,f in [('1516','transfer')]]))
