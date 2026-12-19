from pathlib import Path
import json,csv,statistics
records=list(Path('results').glob('*/*.out'))
pairs=Path('../../round1443/quartic/paired.csv')
index={(float(r['h']),float(r['dt']),int(r['seed']),float(r['noise'])):r for r in csv.DictReader(pairs.open())} if pairs.exists() else {}
rows=[];seen=set()
for f in records:
 x=json.loads(f.read_text())
 k=x['h'],x['dt'],x['seed']
 if not all((*k,n) in index for n in (1e-6,1e-5)):continue
 assert k not in seen
 seen.add(k)
 for n in [1e-6,1e-5]:
  ref=index[*k,n]
  for rule in ['small','medium','quartic']:
   g=[r for r in x['rows'] if r['noise'] in (0,n) and r['rule']==rule]
   ok=len(g)==4
   assert ok==(ref['covered']=='True')
   r=dict(h=k[0],dt=k[1],seed=k[2],noise=n,rule=rule,covered=ok)
   for field in ['before','after','beforeEnd','afterEnd','check','change','endChange']:
    r[field]=max(a[field] for a in g) if ok else None
   for label in ['beforeOK','afterOK']:r[label]=ok and all(a[label] for a in g)
   for field in ['cross','total','terminalCross']:r[field]=sum(a[field] for a in g)
   if ok:assert abs(r['afterEnd']-float(ref[rule]))<1e-8
   assert r['afterOK']==(ref[rule+'OK']=='True')
   rows.append(r)
print(len(seen),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k in sorted({(r['h'],r['dt'],r['noise'],r['rule']) for r in rows}):
  g=[r for r in rows if (r['h'],r['dt'],r['noise'],r['rule'])==k and r['covered']]
  if g:print(*k,len(g),*[statistics.median(r[u] for r in g) for u in ['before','after','beforeEnd','afterEnd']],sum(abs(r['beforeEnd']-r['afterEnd'])>1e-8 for r in g),sum(r['beforeOK'] for r in g),sum(r['afterOK'] for r in g))
