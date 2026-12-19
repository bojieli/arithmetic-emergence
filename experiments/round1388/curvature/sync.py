from pathlib import Path
import subprocess,base64,json,concurrent.futures,sys
def sync(host):
 host,run,folder=host
 d=Path('results')/run/host;d.mkdir(exist_ok=True,parents=True)
 root=Path(f'../../round{run}/{folder}/results')/host
 names=sorted([p.name for p in root.glob('*.out') if not (d/p.name).exists()])
 if not names:return
 ref=Path('../../round1386/affine/results/1370')/host
 names=[n for n in names if (ref/n).exists()][:2]
 if not names:return
 selected={n:[r for r in json.loads((ref/n).read_text()) if r['noise']==1e-6 and r['detector']=='known' and r['start']==1204 and r['eps'] in (0,.006)] for n in names}
 code='names='+repr(selected)+'\n'+Path('remote.py').read_text()
 cmd=f'cd /dev/shm/ae{run} && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
 out=json.loads(subprocess.check_output(['mier-connect','ssh',host,'--',cmd],timeout=150))
 assert sorted(out)==names
 for name,(digest,rows) in out.items():
  assert digest==json.loads((root/name).read_text())['sha256']
  (d/name).write_text(json.dumps(rows))
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(sync,[(h,r,d) for h in ['cloudml','cloudml2','cloudml4','cloudml5'] for r,d in [('1370','lifetime')]]))
