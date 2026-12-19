from run_schedule import *
from pathlib import Path
import os
here=Path.cwd()
os.chdir('../../round162/drift')
import score_drift as s
os.chdir(here)
cases=[]
with gzip.open('extra.gz')as f:
 for n,line in enumerate(f):
  job,row=json.loads(line)
  assert new[n]==job
  a,b,g,_,ids=r.panels[n]
  cases.append(([ids[0],ids[1],ids[3],len(s.O)],a*b%5 if g and min(a,b)>=0 else 5))
  s.O.append(s.bins(row))
assert len(cases)==28
results=[s.stats('gap',cases,[1,-2,2,-1],4,i)for i in range(2)]
Path('results.json').write_text(json.dumps(results))
