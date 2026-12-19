import json,csv,subprocess,base64
from pathlib import Path
p,=Path('../../round1334/continuous/results').glob('*/*_0.5_0.0625_1_1_140.out')
s='names='+repr([p.name])+'\n'+''.join(Path(n+'.py').read_text() for n in ['setup','refit','remote'])
s=s.replace('19201','9601').replace('[1560,seed','[1334,seed').replace('[7201:]','[0:]')
cmd='cd /dev/shm/ae1334 && echo '+base64.b64encode(s.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
digest,rows=json.loads(subprocess.check_output(['mier-connect','ssh',p.parent.name,'--',cmd],timeout=180))[p.name]
assert digest==json.loads(p.read_text())['sha256'] and len(rows)==10
assert not rows[1]['first'] and rows[1]['exact']
assert abs(rows[1]['value']-.31242346859687725)<1e-9
assert all(x['rate']==x['lateRate'] for x in rows if x['readout'])
print('Short-record replay only. Full rate windows used as a fixture. Graphs',sum(r['exact'] for r in rows),'of 10, recovered weak high-noise coupling',rows[1]['value'])
