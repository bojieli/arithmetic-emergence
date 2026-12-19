from pathlib import Path
import json,csv,statistics
rows=[]
for f in sorted(Path('results').glob('*/*.out')):
 src=Path('../../round1479/aperture/results')/f.parent.name/f.name
 ref=Path('../../round1496/gradient/results')/f.parent.name/f.name
 if not ref.exists():continue
 data=json.loads(src.read_text())['rows'][14:]
 old=json.loads(ref.read_text())
 code=int(f.stem.split('_')[4])
 factor=[.8,1,1.25][code]
 for i,(r,x) in enumerate(zip(json.loads(f.read_text()),data,strict=True)):
  assert all(r[k]==x[k] for k in ['seed','eps','noise'])
  def err(v,t):return abs(v/t-1) if v else None
  rows.append(dict(r,code=code,physical=err(r['width'],20*factor/x['scale']),normalized=err(r['ratio'],factor),graph=x['accepted'],original=err(old[i//2]['ratio'],factor) if i%2==0 else None))
assert len(set((r['seed'],r['code'],r['eps'],r['noise']) for r in rows))==len(rows)
print(len(rows)//6,'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 print('profile noise eps n partitions exact graph physical normalized physical-without-graph R1496 median-physical median-normalized')
 for k in sorted({(r['code'],r['noise'],r['eps']) for r in rows}):
  g=[r for r in rows if (r['code'],r['noise'],r['eps'])==k]
  def ok(r,c):return r[c]!=None and r[c]<.02
  print(*k,len(g),sum(r['partition'] for r in g),sum(r['exact'] for r in g),sum(r['graph'] for r in g),*[sum(ok(r,c) for r in g) for c in ['physical','normalized']],sum(ok(r,'physical') and not r['graph'] for r in g),sum(ok(r,'original') for r in g) if k[1]==1e-6 else '-',*[statistics.median(v) if (v:=[r[c] for r in g if r[c]!=None]) else None for c in ['physical','normalized']])
