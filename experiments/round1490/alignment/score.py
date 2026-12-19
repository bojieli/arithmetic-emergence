from pathlib import Path
import statistics,json,csv
seen=set();rows=[];groups=[]
for f in sorted(Path('results').glob('*/*.out')):
 ref=Path('../../round1489/pooled')/f
 if not ref.exists():continue
 x=json.loads(f.read_text());baseline=json.loads(ref.read_text())
 k=x['h'],x['dt'],x['seed']
 assert k==(baseline['h'],baseline['dt'],baseline['seed']) and k not in seen
 seen.add(k)
 for n in [1e-6,1e-5]:
  g=[r for r in x['rows'] if r['noise']==n]
  assert len(g)==18 and {(r['tag'],r['shell']) for r in g}=={(a,b) for a in range(1,7) for b in range(3)}
  for r in g:rows.append(dict(h=k[0],dt=k[1],seed=k[2],**r))
  b,=[r for r in baseline['rows'] if r['scheme']=='pooled' and r['noise']==n and r['rule']=='fit2']
  ok=all(r['exact'] and r['identical'] for r in g)
  groups.append((k[:2]+(n,),max(r['time'] for r in g) if ok else None,b['covered'],b.get('cleanOK',False)))
print(len(seen),'of 24 batches',len(rows),'shells',sum(r['time']!=None and not (r['exact'] and r['identical']) for r in rows),'wrong accepted')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for key in sorted(set(r[0] for r in groups)):
  g=[r for r in groups if r[0]==key]
  times=[r[1] for r in g if r[1]!=None]
  s=[r for r in rows if (r['h'],r['dt'],r['noise'])==key]
  print(*key,'total aligned covered correct original correct',len(g),len(times),sum(t!=None and b for _,t,b,c in g),sum(t!=None and c for _,t,b,c in g),sum(c for _,t,b,c in g),'median max',statistics.median(times) if times else None,max(times,default=None))
  print('shells',len(s),*[sum(r['exact'] and r['identical'] and r['time']<=t for r in s) for t in [0,1,4,16,64,1200]])
