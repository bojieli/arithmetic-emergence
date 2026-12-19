import json,pathlib,csv
rows=[x for f in sorted(pathlib.Path('results').glob('*/*/*.out')) for x in json.loads(f.read_text())]
def key(r):return tuple(float(r[k]) for k in ['seed','h','dt','noise','pulse','length'])
ref={(key(r),r['method']):float(r['peak']) for r in csv.DictReader(open('../../round1603/phase/summary.csv')) }
assert len(rows)==len(ref)==444
assert len({(key(r),r['method']) for r in rows})==444
assert max(abs(r['original']-ref[key(r),r['method']]) for r in rows)<1e-5
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
for noise in [1e-6,1e-5]:
 for length in (32,120):
  for method in ('original','direct','local'):
   a=[r for r in rows if (r['noise'],r['length'],r['method'])==(noise,length,method)]
   b=[r for r in a if r['valid']]
   print(noise,length,method,len(b),sum(r['reduction']<.5 for r in b),sum(r['shifted']>500 for r in b),*[(k,round(min(v),4),round(max(v),4)) for k in ('shifted','linear','rms') for v in [[r[k] for r in b]]])
