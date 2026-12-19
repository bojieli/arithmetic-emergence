from collections import defaultdict,Counter
import json,gzip,math,statistics as st
from pathlib import Path
out=defaultdict(list);paired=defaultdict(list)
for obs,(t,job,peak),pred in zip(map(json.loads,gzip.open('inputs.gz')),map(json.loads,gzip.open('key.gz')),json.loads(Path('predictions.json').read_text()),strict=True):
 D,q,a,b,c,d,m,L,n,g,x,y,z,h,amp,s,*p=job
 key=str(q) if m==15 and g else 'omit' if g else 'off'
 if key=='off':
  out[key].append(pred is None);continue
 if m==15 and q:paired[(abs(q),x)].append(obs)
 k,start,shift,label,res,wave=pred
 err=math.dist(wave,obs[265:])/math.hypot(*obs[265:])
 target=q*(a*b-c*d)%5 if m==15 and q else 5
 out[key].append([k==abs(q),start==t,abs(s-shift),label==target,err,k,label,target,min(u for j,u in enumerate(res)if j!=k)/max(1e-60,res[k])])
for k,z in sorted(out.items()):
 if k=='off':print(k,len(z),sum(z));continue
 print(k,len(z),'class,timing,distance,arithmetic,forecast,joint',*[sum(x[j]for x in z)for j in (0,1)],sum(x[2]<.005 for x in z),sum(x[3]for x in z),sum(x[4]<.01 for x in z),sum(x[0]and x[1]and x[2]<.005 and x[3]and x[4]<.01 for x in z))
 print('class breakdown',Counter(x[5]for x in z),'min alt RSS ratio',min(x[-1]for x in z))
assert len(paired)==1250
print('reflection pairs',len(paired),'max pointwise discrepancy',max(abs(a-b)for first,other in paired.values()for a,b in zip(first,other)))
Path('results.json').write_text(json.dumps(out))
