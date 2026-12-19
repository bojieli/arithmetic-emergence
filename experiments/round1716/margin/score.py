import json
from pathlib import Path
files=sorted(Path('results').glob('*/*/*.out'))
frozen=Path('intervals.json')
if not frozen.exists():
 train=[json.loads(f.read_text()) for f in files if f.name in ('1.25_0.5_0.125_1_1_4401.out','1.25_0.5_0.125_1_1_4407.out')]
 if len(train)<2:raise SystemExit('awaiting training')
 intervals=[]
 for rows in zip(*train):
  s=list(map(min,zip(*(r['starts'] for r in rows))))
  e=list(map(min,zip(*(r['ends'] for r in rows))))
  margin,neglen,ni=max((min(x,e[j]),i-j,-i) for i,x in enumerate(s) for j in range(i,len(e)))
  intervals.append([4800-ni,6000-ni-neglen])
 frozen.write_text(json.dumps(intervals))
for f in files:
 ref=Path('../../round1693/memory')/f
 good=ref.exists() and all(r['valid'] for r in json.loads(ref.read_text()))
 for r,(i,j) in zip(json.loads(f.read_text()),json.loads(frozen.read_text())):
  p,q=r['starts'][i-4800],r['ends'][j-6000]
  print(f.stem,r['w'],[14900+t/2 for t in [i,j,i+4,j+6]],p,q,good,min(p,q)>0,1e6/(j-i+1))
