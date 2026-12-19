from pathlib import Path
import json,base64,subprocess
f=next(Path('../../round1685/pulse/results/1676/cloudml').glob('*4401.out'))
src=Path('remote.py').read_text().replace('(0,1695,2260)','(0,)')
code='names='+repr([f.name])+'\n'+src
cmd='cd /dev/shm/ae1676 && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
digest,data=json.loads(subprocess.check_output(['mier-connect','ssh','cloudml','--',cmd]))[f.name]
for r in data:
 for i,y in enumerate(r['scores']):
  for j,l in enumerate([600,1200]):
   ref=next(t for t in json.loads(f.read_text()) if t[:4]==[r['site'],i,12,l])
   assert max(abs(x-z) for x,z in zip(ref[5],y['full'][j]))<1e-5
 print(r['site'],r['valid'],r['odd'],r['raw']['amp'])
