from pathlib import Path
import csv,json,collections
files=list(Path('results').glob('*/*/*.out'))
rows=[];g=collections.defaultdict(list);seen=set();pairs=collections.defaultdict(dict)
for f in sorted(files):
 a=json.loads(f.read_text())
 assert len(a) in [6,12,18]
 for r in a:
  k=tuple(r[j] for j in ['width','h','dt','noise','window','seed','b'])
  assert k not in seen
  seen.add(k);g[k[:5]].append(r);rows.append(r)
  if r['window']==32:pairs[k[1:]][k[0]]=r['paired']
print(len(files),'of 72 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k,a in sorted(g.items()):
  print(k,len(a)//2,'seeds, worst ppm unforced forced paired late linear quadratic',*[round(max(r[j] for r in a)*1e6,2) for j in ['unforced','forced','paired','late','linear','quadratic']])
 for k in sorted({i[:3] for i in pairs}):
  a=[v for i,v in pairs.items() if i[:3]==k and 96 in v and 576 in v]
  if a:print(k,'fast larger',sum(v[96]>v[576] for v in a),'of',len(a))
