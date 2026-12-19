from pathlib import Path
import csv,json
rows=[];checks=[]
for f in sorted(Path('results').glob('*/*.out')):
 _,h,d,_,_,seed=f.stem.split('_')
 b=Path('../../round1302/balance')/f
 if not b.exists():continue
 for x,y in zip(json.loads(f.read_text()),json.loads(b.read_text()),strict=True):
  i,t,pair,lap,mean,q0,q1,c0,c1,closure=x
  assert x[:5]==y[:5] and closure<10
  checks.append(abs(sum(x[5:-1])-y[5]))
  rows.append(dict(h=float(h),dt=float(d),seed=int(seed),eps=[0,.001,.003,.01][i],start=t,pair=pair,q0=q0,q1=q1,c0=c0,c1=c1,closure=closure))
print(len(rows)//2,'of 72 batches, worst mismatch ppm',max(checks,default=None))
if rows:
 assert max(checks)<.001
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for key in sorted(set((x['h'],x['dt'],x['eps']) for x in rows)):
  a=[r for r in rows if (r['h'],r['dt'],r['eps'])==key]
  print(key,len(a),'ranges quad launch, quad other, cubic launch, cubic other ppm',*[tuple(round(fn(r[k] for r in a),3) for fn in (min,max)) for k in ('q0','q1','c0','c1')])
