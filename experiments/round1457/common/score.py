from pathlib import Path
import csv,json
files=sorted(Path('results').glob('*/*/*.out'))
data={}
for f in files:
 for r in json.loads(f.read_text()):
  k=r['h'],r['dt'],r['window'],r['s']
  assert k not in data
  data[k]=r
print(len(files),'of 24 batches',len(files)*32,'checks',max((r['check'] for r in data.values()),default=None))
for k,r in sorted(data.items()):
 ref=data.get((*k[:3],1.25))
 if not ref:continue
 for t in 'ICD':r[t+'ratio']=r[t]/ref[t]
 assert abs(r['Iratio']*r['Cratio']-r['Dratio'])<1e-10
 r['passed']=r['Dratio']<1 and r['Iratio']<r['Cratio']
 if k[-1] in (1.25,1.375,1.5):print(*k,*[r[t] for t in ('individual','common','extra','Iratio','Cratio','Dratio','passed')])
if data:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,max(data.values(),key=len));w.writeheader();w.writerows(data.values())
if len(files)==24:assert len(data)==60
