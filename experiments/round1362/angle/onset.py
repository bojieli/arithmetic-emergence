from pathlib import Path
import json,csv
files=sorted(Path('results').glob('1362/*/*.out'))
print(len(files),'of 24 batches')
rows=[x for f in files for x in json.loads(f.read_text())]
series={(x['h'],x['dt'],x['angle']):x['trace'] for x in rows if x['eps']==0}
for x in rows:x.pop('trace')
assert len(rows)==len(set((r['angle'],r['eps'],r['h'],r['dt']) for r in rows))==5*len(files)
if rows:
 with open('onset.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for x in sorted(rows,key=lambda r:(r['h'],r['dt'],r['angle'],r['eps'])):
  if x['eps'] in [0,.006]:print(*[x[k] for k in ['h','dt','angle','eps','drift','cross','phase','loss']])
import cmath
for h,d in sorted({k[:2] for k in series}):
 a=[series.get((h,d,j),[]) for j in range(8)]
 if min(map(len,a))!=30001:continue
 for end in [7500,15000]:
  q=[x[:2*end+1] for x in a]
  means=[sum(x)/8 for x in zip(*q)]
  peaks=[max(map(abs,x)) for x in q]
  print(h,d,end,'min and max drift',min(peaks),max(peaks),'mean peak',max(map(abs,means)),
        'max departure from mean',max(abs(v-m) for x in q for v,m in zip(x,means)))
  for k in [1,2]:
   w=[cmath.exp(-2j*cmath.pi*k*j/8)/4 for j in range(8)]
   print('harmonic',5*k,'amplitude',max(abs(sum(c*t for c,t in zip(w,x))) for x in zip(*q)))
