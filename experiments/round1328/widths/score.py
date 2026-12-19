from pathlib import Path
from jobs import schedule
import json,csv,math
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
assert len(expected)==24
seen=set();rows=[];checks=[];hashes={}
for f in sorted(Path('results').glob('*/*.out')):
 s,h,d,case,_,seed=expected[f.name]
 assert f.name not in seen
 seen.add(f.name)
 data=json.loads(f.read_text())
 assert data['sha256'] not in hashes
 hashes[data['sha256']]=f
 a=data['rows']
 assert len(a)==40
 assert case==3
 for i,x in enumerate(a):
  assert (x['h'],x['dt'],x['seed'],x['window'],x['eps'],x['noise'])==(h,d,seed,i//2%4,[0,.001,.003,.006,.01][i//8],[1e-6,1e-5][i%2])
  assert all(math.isfinite(v) for v in x.values() if v is not None)
 for i in range(5):
  for j in (0,1):
   g=a[i*8+j:i*8+8:2];x=g[0]
   r={k:x[k] for k in ('h','dt','seed','eps','noise','power','total','rate0','rate1','pair','pooled','energy_error')}
   r.update(case=case,scale=s,physical=all(y['physical'] for y in g),retention=min(y['retention'] for y in g),drift=max(y['drift'] for y in g),readable=all(y['readable'] for y in g),timing=max(x[k] for k in ('rate0','rate1','pair'))<=.0005)
   r['joint']=r['physical'] and r['timing'] and r['pooled']
   rows.append(r)
print(len(seen),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 Path('raw.sha256').write_text(''.join(f'{k}  {v.parent.name}/{v.stem}.raw\n' for k,v in hashes.items()))
 print('worst energy',max(r['energy_error'] for r in rows))
 for s in sorted(set(r['scale'] for r in rows)):
  a=[r for r in rows if r['scale']==s and r['eps']==0 and r['noise']==1e-6]
  ppm=max(max(r[k] for k in ['pair','rate0','rate1']) for r in a)*1e6
  print(s,len(a),'meshes, peak ppm',ppm,'min retention',min(r['retention'] for r in a),'improved',len(a)==3 and ppm<643,'timing',len(a)==3 and ppm<=500)
  for e in [0,.001,.003,.006,.01]:
   print(e,'joint low/high',*[sum(r['joint'] for r in rows if r['scale']==s and r['eps']==e and r['noise']==noise) for noise in [1e-6,1e-5]])
