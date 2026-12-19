import csv,json,hashlib,math
from pathlib import Path
assert hashlib.sha256(Path('sealed.csv').read_bytes()).hexdigest()==Path('seal.sha256').read_text().split()[0]
pred={(float(r['h']),float(r['dt']),int(r['lo'])):r for r in csv.DictReader(open('sealed.csv'))}
files=sorted(Path('../../round1617/moment/results').glob('*/*.out'))
print(len(files),'of 24 batches')
rows=[]
for f in files:
 for r in json.loads(f.read_text())['rows']:
  if r['arm']!=0 or 'odd' not in r:continue
  for l in (384,96):
   p=pred[r['h'],r['dt'],l];z=r['odd']
   rms,peak,a,b=z['G']
   baseline=math.hypot(a,b)
   err=math.hypot(a-float(p['end0']),b-float(p['end1']))
   correct=z['projection']*float(p['projection'])>0
   rows.append(dict(h=r['h'],dt=r['dt'],noise=r['noise'],seed=r['seed'],lo=l,zero=baseline,err=err,better=err<baseline,correct=correct,rms=rms,peak=peak,a=a,b=b,projection=z['projection']))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k in pred:
  for noise in (1e-6,1e-5):
   a=[r for r in rows if (r['h'],r['dt'],r['lo'])==k and r['noise']==noise]
   if a:print(k,noise,len(a),'improved, sign, both',sum(r['better'] for r in a),sum(r['correct'] for r in a),sum(r['better'] and r['correct'] for r in a))
