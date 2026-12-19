from pathlib import Path
from collections import defaultdict
import json
trials=defaultdict(list)
for line in Path('late.dat').read_text().splitlines():
 x=line.split()
 N,mag,gap,scale,test,t=map(int,x[:6])
 key=N,mag,gap,scale,test
 assert t==1+len(trials[key])
 trials[key].append(tuple(map(float,x[6:8])))
out={}
for tag,trial in trials.items():
 N,m,g,s,k=tag
 assert len(trial)==20*N+40
 diffs=[x for x,y in trial]
 assert max(diffs[:N])==0 and (not k or max(diffs)==0)
 thresholds=[next((i+1 for i,x in enumerate(diffs) if x>f),None) for f in (1.e-12,1.e-9,1.e-6)]
 out['/'.join(map(str,tag))]=dict(peak=max(diffs),time=diffs.index(max(diffs))+1,thresholds=thresholds,max_visible=max(y for x,y in trial),onset=diffs[N])
 if g==4 and k==0:print(tag,thresholds,max(diffs),diffs.index(max(diffs))+1)
assert len(out)==44
Path('late.json').write_text(json.dumps(out,indent=1))
