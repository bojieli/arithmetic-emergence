from pathlib import Path
import csv,json
data=[];seen=set()
for f in sorted(Path('results').glob('*/*/*.out')):
 ref=Path('../../round1567/weak')/f
 if not ref.exists():continue
 old,=json.loads(ref.read_text())
 rows=json.loads(f.read_text())
 assert len(rows)==6
 key=old['seed'],old['h']
 assert key not in seen
 seen.add(key)
 for k,v in old.items():
  assert v==rows[0][k] or (isinstance(v,float) and abs(v-rows[0][k])<1e-8)
 for i,r in enumerate(rows):
  assert r['trial']==i and (r['seed'],r['h'])==key
  r['same']=all(r[k]==rows[0][k] for k in ['firstHash','finalHash','old','accepted','exact','speed','stage'])
  r['pass']=r['exact'] and r['speed']
  data.append(r)
print(len(seen),'of 24 batches')
if data:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,data[0]);w.writeheader();w.writerows(data)
 for h in sorted({r['h'] for r in data}):
  group=[r for r in data if r['h']==h]
  fresh=[r for r in group if r['trial']>=2]
  print(h,'relabel changes',[r['seed'] for r in group if r['trial']==1 and not r['same']])
  print('fresh',len(fresh),'first accepted, final accepted, exact, exact with speed',*[sum(r[k] for r in fresh) for k in ['old','accepted','exact','pass']])
  print('passes',{s:sum(r['pass'] for r in fresh if r['seed']==s) for s in sorted({r['seed'] for r in fresh})})
