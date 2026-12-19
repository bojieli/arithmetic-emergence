from pathlib import Path
import os,sys
out=Path.cwd()
os.chdir('../../round143/delivery');sys.path.insert(0,'.')
from score import *
rows=json.load(open(out/'gain.json'));ref=angle(rows[-1][1])
assert all(x<y for x,y in zip(ref,ref[1:]))
base=json.load(open('primary.json'))
import statistics
for mult in [1,1024]:
 count=Counter()
 for j,r in rows:
  v=[x.copy()for x in r]
  for x in v:
   for i in [11,16,21]:x[i]/=mult
  z=summarize(j,v,ref)
  u=z['normal'][0]
  if z['want']==5:
   if j[4]:count['quiet' if u['active']==0 else 'false']+=1
   continue
  count['pass' if passing(z)else 'fail']+=1
  b=next(t for k,t in base if k[2:4]==j[2:4] and k[6]==.001 and k[-1]==19.5)
  n=round(summarize(j,b,ref)['normal'][0]['source']['time']*10)
  ratios=[r[n][i]/b[n][i] for i in [11,16,21]]
  print(mult,j[3],j[-1],z['want'],u['label'],u['wrong'],*[round(u.get('report',{}).get(k,-1),6) for k in ['time','intensity','charge','ageError']],passing(z),'gain',*[round(v,2)for v in ratios])
 print(count)
