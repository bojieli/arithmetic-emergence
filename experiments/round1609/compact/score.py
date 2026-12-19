from pathlib import Path
import csv,json,collections
files=list(Path('results').glob('*/*/*.out'))
assert len(files)==72
rows=[r for f in sorted(files) for r in json.loads(f.read_text())]
def key(x):return tuple(float(x[k]) for k in ['seed','h','dt','pulse','noise','width'])
ref={(key(r),r['length']):max(float(r['individual']),float(r['pair'])) for r in csv.DictReader(open('../../round1606/lattice/summary.csv')) if r['method']=='original'}
d={(key(r),k):r[k] for r in rows if r['label']=='dense' and r['width']==96 for k in ['32','120','1200']}
assert ref.keys()==d.keys() and max(abs(v-ref[k]) for k,v in d.items())<1e-5
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
for noise in [1e-6,1e-5]:
 for label in ['dense','3592_8','3592_16','3592_24','2400_16']:
  groups=collections.defaultdict(list)
  for r in rows:
   if r['label']==label and r['noise']==noise:groups[r['h'],r['dt'],r['width'],r['seed']].append(r)
  assert all(len(a)==3 and len({x['pulse'] for x in a})==3 for a in groups.values())
  counts=[]
  for h,d in [(1,.125),(1,.0625),(.5,.0625)]:
   for width in [96,384,576]:
    a=[groups.get((h,d,width,s),[]) for s in range(146,153)]
    counts.append(sum(len(g)==3 and all(x['passed'] for x in g) for g in a))
  print(noise,label,'passed',sum(counts),counts,'read',sum(all(x['valid'] for x in g) for k,g in groups.items() if k[-1]!=145),'seed145',sum(all(x['passed'] for x in g) for k,g in groups.items() if k[-1]==145))
