from pathlib import Path
import base64,json,subprocess
old=Path('../../round1343/twice/results/cloudml/1.75_1_0.125_1_1_145.out')
src=Path('analyze.py').read_text().split('_,prefix=run')[0].replace('Path("gains.json")','Path("/dev/shm/ae1392/gains.json")')
src+='\nprint(json.dumps(run("'+old.stem+'.raw",29400)))'
cmd='cd /dev/shm/ae1343 && echo '+base64.b64encode(src.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
digest,rows=json.loads(subprocess.check_output(['mier-connect','ssh','cloudml','--',cmd]))
ref=json.loads(old.read_text())
assert digest==ref['sha256']
for x,y in zip(rows,ref['rows'][10:],strict=True):
 for k,v in y.items():
  if v is None or isinstance(v,bool):assert x[k]==v
  else:assert abs(x[k]-v)<1e-7
transfer=json.loads((Path('../../round1391/transfer/results/1343/cloudml')/old.name).read_text())
for y in transfer:
 x,=[r for r in rows if r['eps']==y['eps'] and r['noise']==1e-6]
 assert abs(x[y['location']+'Rate']-y['peak'])<1e-7
print(len(rows),'original records and',len(transfer),'adjusted peaks matched')
