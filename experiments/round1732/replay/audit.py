from pathlib import Path
import hashlib,base64,json,subprocess,concurrent.futures
def collect(job):
 run,folder,host=job
 local=Path(f'../../round{run}/{folder}/results')/host
 dest=Path('results')/str(run)/host;dest.mkdir(parents=True,exist_ok=True)
 names=[f.name for f in local.glob('*.out') if not (dest/f.name).exists() and '_0.125_' not in f.name]
 if not names:return
 src=f'names={names!r}\n'+"""from pathlib import Path
import hashlib,numpy as np,json
def get(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(38401,5,388))
 return [hashlib.sha256(a).hexdigest()]+[hashlib.sha256(np.ascontiguousarray(a[:,i])).hexdigest() for i in range(5)]
print(json.dumps({name:get(name) for name in names}))
"""
 cmd=f'cd /dev/shm/ae{run} && echo '+base64.b64encode(src.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
 data=json.loads(subprocess.check_output(['mier-connect','ssh',host,'--',cmd],timeout=300))
 for name,d in data.items():
  assert d[0]==json.loads((local/name).read_text())['sha256']
  temp=dest/(name+'.tmp');temp.write_text(json.dumps(d[1:]));temp.replace(dest/name)
with concurrent.futures.ThreadPoolExecutor(3) as pool:
 list(pool.map(collect,[(r,f,h) for r,f in [(1676,'late'),(1692,'pair'),(1730,'refinement')] for h in ['cloudml','cloudml2','cloudml4','cloudml5']]))
root=Path('results')
for f in sorted((root/'1730').glob('*/*.out')):
 if '_0.03125_' in f.name:continue
 a=json.loads(f.read_text())
 for ref,ii in [('1676',[0,1,2]),('1692',[0,3,4])]:
  matches=list((root/ref).glob('*/'+f.name))
  assert len(matches)<=1
  if matches:print(f.name,ref,[a[i]==x for i,x in zip(ii,json.loads(matches[0].read_text())[:3])])
