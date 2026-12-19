import json,subprocess
from pathlib import Path
f=Path('../../round1383/reversal/results/cloudml/1.25_1_0.125_3_32_158.out')
cmd=f'cd /dev/shm/ae1397 && OPENBLAS_NUM_THREADS=1 python3 analyze.py /dev/shm/ae1383/{f.stem}.raw'
r=json.loads(subprocess.check_output(['mier-connect','ssh','cloudml','--',cmd]))
old=json.loads(f.read_text())
assert old['sha256']==r['sha256']
err=[]
for x,y in zip(r['rows'][:8],old['rows'][:8],strict=True):
 for k,v in y.items():
  if v==None:
   assert k in ('odd','even','prediction_error','end_shift') or x[k]==None
  else:err.append(abs(v-x[k]))
for x,y in zip(r['rows'][24:],old['rows'][24:],strict=True):
 err.extend([abs(x['fullOdd']-y['odd']),abs(x['fullEven']-y['even'])])
assert max(err)<1e-7
print(len(err),'replay checks',max(err))
