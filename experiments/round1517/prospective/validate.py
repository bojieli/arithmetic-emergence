import runpy,base64,tempfile,subprocess,json,csv
from pathlib import Path
evaluate=runpy.run_path('score.py')['evaluate']
root=Path('../../round1434/spatial/results/cloudml')
f,=root.glob('*_3301.out')
src='names='+repr([f.name])+'\n'+Path('remote.py').read_text()
cmd='cd /dev/shm/ae1434 && echo '+base64.b64encode(src.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
digest,(ages,meta)=json.loads(subprocess.check_output(['mier-connect','ssh','cloudml','--',cmd],timeout=150))[f.name]
assert digest==json.loads(f.read_text())['sha256']
with tempfile.TemporaryDirectory() as tmp:
 p=Path(tmp)/f.name
 p.write_bytes(base64.b64decode(ages))
 p.with_suffix('.json').write_text(json.dumps(meta))
 rows=evaluate(p,f,[.001,.003,.006,.01])
refs={float(r['eps']):r for r in csv.DictReader(open('../../round1515/readings/summary.csv')) if int(r['seed'])==3301 and float(r['h'])==2/3}
checks=[]
for r in rows[1:]:
 for k,v in r.items():
  if k.startswith(('fixed','prefix')) or k=='weight':
   ref=refs[r['eps']][k]
   if isinstance(v,bool):assert str(v)==ref
   else:checks.append(abs(v-float(ref)))
assert len(checks)==63 and max(checks)<1e-8
print('R1434 seed 3301',len(checks),'numeric comparisons, max difference',max(checks),'12 verdicts reproduced')
