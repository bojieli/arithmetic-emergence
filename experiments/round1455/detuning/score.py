from pathlib import Path
import csv,json,math,statistics
def read(path):
 with open(path) as f:return list(csv.DictReader(f))
peaks={(float(x['h']),float(x['dt']),float(x['s'])):x for x in read('../../round1454/branches/summary.csv')}
refs={(float(x['h']),float(x['dt']),int(x['start'])):x for x in read('../../round1408/beat/summary.csv') if float(x['beta'])==.32 and x['mode']=='plus'}
data={};checks=[]
for f in Path('results').glob('*/*/*.out'):
 x=json.loads(f.read_text());k=x['h'],x['dt'],x['s']
 assert k not in data
 if k not in peaks:continue
 if x['s']==1.25:
  if not all((*k[:2],t) in refs for t in (7500,15000)):continue
  for label,t in [('early',7500),('late',15000)]:
   for i in '01':checks.append(abs(x[label+i]-float(refs[(*k[:2],t)]['w'+i])))
 data[k]=x
assert max(checks,default=0)<1e-9
print(len(data),'of 24 batches',len(checks),'checks',max(checks,default=0))
rows=[]
for k,x in sorted(data.items()):
 ref=(*k[:2],1.25)
 if ref not in data:continue
 for i,branch in enumerate(('ordinary','central')):
  gap=x['earlyGap'+str(i)]
  base=data[ref]['earlyGap'+str(i)]
  pred=float(peaks[ref][branch])*gap/base if min(gap,base)>0 else None
  obs=float(peaks[k][branch])
  old=float(peaks[ref][branch])*(1.25/k[2])**2
  rows.append(dict(**x,branch=branch,observed=obs,widthPred=old,widthError=abs(obs-old),pred=pred,error=abs(obs-pred) if pred else None,passed=bool(pred and abs(obs-pred)<=.1*pred+2*math.pi/15000)))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for h,d,b in sorted({(r['h'],r['dt'],r['branch']) for r in rows}):
  g=[r for r in rows if (r['h'],r['dt'],r['branch'])==(h,d,b) and r['s']!=1.25]
  if g:print(h,d,b,len(g),sum(r['passed'] for r in g),statistics.median(r['error'] if r['error'] is not None else math.inf for r in g),statistics.median(r['widthError'] for r in g))
