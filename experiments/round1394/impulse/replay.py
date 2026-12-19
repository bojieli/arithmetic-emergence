import json,subprocess
from pathlib import Path
f=next(Path('../../round1350/paired/results/1349/cloudml').glob('*_96_*.out'))
cmd=f'cd /dev/shm/ae1394 && OPENBLAS_NUM_THREADS=1 python3 analyze.py /dev/shm/ae1349/{f.stem}.raw'
res=json.loads(subprocess.check_output(['mier-connect','ssh',f.parent.name,'--',cmd]))
assert res['sha256']==json.loads((Path('../../round1349/durations/results/cloudml')/f.name).read_text())['sha256']
errors=[]
for r in json.loads(f.read_text()):
 i=6+2*(r['b']<0)+(r['noise']==1e-5)
 row=res['rows'][i]
 assert row['pulse']==r['b']
 errors.append(abs(row['obsPaired' if r['noise'] else 'sitePaired'][str(r['window'])]-r['paired']))
assert max(errors)<1e-7
print(f.name,len(errors),'paired checks',max(errors))
