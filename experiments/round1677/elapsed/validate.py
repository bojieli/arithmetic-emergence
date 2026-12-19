import json,subprocess,base64
from pathlib import Path
f=next(Path('../../round1664/standing/results/cloudml').glob('*_4401.out'))
s=Path('remote.py').read_text().replace('u=a[:,i]','u=a[:,2]').replace('rows[i]',"dict(pre=0,**rows[2])")
s='names='+repr([f.name])+'\n'+s
cmd='cd /dev/shm/ae1664 && echo '+base64.b64encode(s.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
s=s.replace('ratio=float(np.linalg.norm(b)/np.linalg.norm(a))','ratio=None')
cmd='cd /dev/shm/ae1664 && echo '+base64.b64encode(s.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
digest,rows=json.loads(subprocess.check_output(['mier-connect','ssh','cloudml','--',cmd]))[f.name]
assert digest==json.loads(f.read_text())['sha256']
for r in rows:
 ref=max(t['upper'] for t in json.loads(Path('../../round1675/sine/fitclock.json').read_text()) if t['site']==r['site'] and t['degree']==5)
 assert abs(max(r['scores'][0]['raw'])-ref)<1e-4
 print(r['site'],max(r['scores'][0]['raw']),ref)
