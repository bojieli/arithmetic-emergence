from pathlib import Path
import csv,json
rows=[];seen=set()
for p in sorted(Path('results').glob('*/*.out')):
 ref=Path('../../round1490/alignment')/p
 if not ref.exists():continue
 x=json.loads(p.read_text());a=json.loads(ref.read_text())
 b=json.loads((Path('../../round1489/pooled')/p).read_text())
 k=x['h'],x['dt'],x['seed']
 assert all(k==(r['h'],r['dt'],r['seed']) for r in (a,b)) and k not in seen
 seen.add(k)
 assert len(x['rows'])==40
 for noise in [1e-6,1e-5]:
  same=[r for r in a['rows'] if r['noise']==noise]
  assert len(same)==18
  ok=all(r['exact'] and r['identical'] for r in same)
  pred,=[r for r in b['rows'] if r['noise']==noise and r['rule']=='fit2' and r['scheme']=='pooled']
  for method in ['center','normalized']:
   for end in [4,16,64,300,1200]:
    g=[r for r in x['rows'] if (r['noise'],r['method'],r['end'])==(noise,method,end)]
    assert len(g)==2 and [r['side'] for r in g]==[0,2]
    exact=all(r['wrong']==0 for r in g)
    rows.append(dict(h=k[0],dt=k[1],seed=k[2],noise=noise,method=method,end=end,inner=g[0]['wrong'],outer=g[1]['wrong'],nearest=sum(r['nearest'] for r in g),exact=exact,recovered=exact and ok and pred['covered'],correct=exact and ok and pred.get('cleanOK',False)))
print(len(seen),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 def key(r):return tuple(r[k] for k in ('h','dt','noise','method','end'))
 for k in sorted(set(map(key,rows))):
  g=[r for r in rows if key(r)==k]
  print(*k,len(g),*[sum(r[j] for r in g) for j in ['exact','recovered','correct','inner','outer','nearest']])
