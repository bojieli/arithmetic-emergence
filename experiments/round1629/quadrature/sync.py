from pathlib import Path
import json,subprocess,base64,concurrent.futures
def sync(job):
 host,run,folder=job
 root=Path(f'../../round{run}/{folder}/results')/host
 dest=Path('results')/run/host;dest.mkdir(exist_ok=True,parents=True)
 names=sorted(f.name for f in root.glob('*.out') if not (dest/f.name).exists())
 if not names:return
 if not Path('anchors.json').exists():names=[n for n in names if n=='1.25_0.5_0.125_1_1_3801.out']
 if not names:return
 anchors=json.loads(Path('anchors.json').read_text()) if Path('anchors.json').exists() else {}
 code=f'anchors={anchors!r};names={names!r}\n'+''.join(Path(n+'.py').read_text() for n in ['remote'])
 cmd=f'cd /dev/shm/ae{run} && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
 result=json.loads(subprocess.check_output(['mier-connect','ssh',host,'--',cmd],timeout=600))
 for name in names:
  digest,measurements=result[name]
  assert digest==json.loads((root/name).read_text())['sha256']
  if not anchors:
   with open('anchors.json','x') as f:json.dump({x['site']+str(x['span']):[x['i'],x['j']] for x in measurements},f)
  tmp=dest/(name+'.tmp');tmp.write_text(json.dumps(measurements));tmp.replace(dest/name)
if not Path('anchors.json').exists():sync(('cloudml','1596','compact'))
import hashlib
if Path('seal.sha256').exists():assert hashlib.sha256(Path('anchors.json').read_bytes()).hexdigest()==Path('seal.sha256').read_text().split()[0]
else:quit()
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(sync,[(h,r,f) for h in ['cloudml','cloudml2','cloudml4','cloudml5'] for r,f in [('1596','compact')]]))
