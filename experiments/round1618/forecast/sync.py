from pathlib import Path
import json,subprocess,base64,concurrent.futures
expected=Path('../../round1605/invert/table.sha256').read_text().split()[0]
def run(host):
 dest=Path('results')/host;dest.mkdir(exist_ok=True,parents=True)
 groups={};roots={}
 for folder in ('1349/durations','1344/pulse'):
  for f in (Path('../../round'+folder+'/results')/host).glob('*.out'):
   s,h,d,w,_,seed=f.stem.split('_')
   key='_'.join([h,d,seed])
   if (dest/(key+'.out')).exists():continue
   groups.setdefault(key,[]).append(f.name);roots[f.name]=f
 if not groups:return
 assert all(len(g)==3 for g in groups.values())
 code=f'expected={expected!r};groups={groups!r}\n'+Path('remote.py').read_text()
 cmd='cd /dev/shm && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
 ans=json.loads(subprocess.check_output(['mier-connect','ssh',host,'--',cmd],timeout=300))
 for key,(hashes,rows) in ans.items():
  assert all(sha==json.loads(roots[n].read_text())['sha256'] for n,sha in hashes.items())
  (dest/(key+'.out')).write_text(json.dumps(rows))
with concurrent.futures.ThreadPoolExecutor(4) as p:list(p.map(run,['cloudml','cloudml2','cloudml4','cloudml5']))
