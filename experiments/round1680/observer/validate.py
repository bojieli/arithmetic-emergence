from pathlib import Path
import base64,json,subprocess
f=next(Path('../../round1664/standing/results/cloudml').glob('*_4401.out'))
ref=json.loads((Path('../../round1679/axes/results/1664/cloudml')/f.name).read_text())
s=Path('remote.py').read_text().split('def allarms')[0].replace('shift=[0,.02,-.02,.02,-.02][arm]*incident','shift=0*incident').replace("row['pre']","0")
s+=f'print(json.dumps(sample({f.name!r},1622,2)))'
cmd='cd /dev/shm/ae1664 && echo '+base64.b64encode(s.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
digest,rows=json.loads(subprocess.check_output(['mier-connect','ssh','cloudml','--',cmd]))
assert digest==json.loads(f.read_text())['sha256']
for r in rows:
 q=next(q for q in ref if q['noise']==r['noise'] and q['trial']==1622)
 assert r['passed']==q['passed'] and abs(r['maximum']-q['maximum'])<1e-5
 print(r['noise'],r['maximum'],r['passed'])
