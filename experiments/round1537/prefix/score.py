from pathlib import Path
import csv,json,collections
rows=[];groups=collections.defaultdict(list);paired=collections.defaultdict(list)
for f in sorted(Path('results').glob('*/*/*.out')):
 run=f.parents[1].name
 code=int(f.stem.split('_')[4])
 if run=='1479':
  ref=Path('../../round1536/groups/results')/f.parent.name/f.name
  if not ref.exists():continue
  prev=json.loads(ref.read_text())
 data=json.loads(f.read_text())
 assert len(data)==54
 for i,x in enumerate(data):
  if run=='1479' and x['time']==1200:
   old=prev[i//9]
   for k in ['seed','eps','noise','partition','exact','width']:assert old[k]==x[k]
  target=(20/1.75)*([.8,1,1.25][code] if run=='1479' else 1)
  x.update(run=run,code=code,within=x['width'] is not None and abs(x['width']/target-1)<.02)
  rows.append(x)
  groups[run,code,x['noise'],x['eps'],x['time']].append(x)
  if run=='1497' and x['exact']:paired[x['seed'],x['eps'],x['noise'],x['time']].append(x['width'])
assert len({tuple(x[k] for k in ['run','code','seed','eps','noise','time']) for x in rows})==len(rows)
assert all(len(set(v))==1 for v in paired.values())
print(len(rows)//54,'of 48 batches','matched exterior triples',sum(len(v)==3 for v in paired.values()))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 print('run code noise eps time n accepted exact width-within-2%')
 for k,g in sorted(groups.items()):print(*k,len(g),*[sum(r[c] for r in g) for c in ['partition','exact','within']])
