from pathlib import Path
import csv,json,math,statistics
rows={}
for p in Path('results').glob('*/*/*.out'):
 x=json.loads(p.read_text())
 key=x['h'],x['dt'],x['s']
 assert key not in rows
 rows[key]=x
print(len(rows),'of 24 batches')
for (h,d,s),r in sorted(rows.items()):
 ref=rows.get((h,d,1.25))
 if ref:
  for k in ['ordinary','central']:
   pred=ref[k]*(1.25/s)**2
   r[k+'ScaledError']=abs(r[k]-pred)
   r[k+'FixedError']=abs(r[k]-ref[k])
   r[k+'Pass']=r[k+'ScaledError']<=.1*pred+2*math.pi/15000
 print(h,d,s,*[r[k] for k in ['dominant','difference','ordinary','central','cancel']])
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,max(rows.values(),key=len).keys());w.writeheader();w.writerows(rows.values())
 for h,d,s in sorted(rows):
  if s!=1.25:continue
  g=[r for (a,b,c),r in rows.items() if (a,b)==(h,d) and c!=1.25]
  for k in ['ordinary','central']:
   if g:print(h,d,k,len(g),sum(r[k+'Pass'] for r in g),*[statistics.median(r[k+v+'Error'] for r in g) for v in ['Scaled','Fixed']])
