import csv,json,statistics
from pathlib import Path
data={}
for p in Path('results').glob('*/*/*.out'):
 r=json.loads(p.read_text())
 k=(r['h'],r['d'],r['s'])
 assert k not in data
 data[k]=r
print(len(data),'of 24 batches')
rows=[]
for (h,d,s),r in sorted(data.items()):
 ref=data.get((h,d,1.25))
 for t in ['peak','envelope']:
  rec=dict(h=h,dt=d,width=s,signal=t)
  for mode in ['fixed','scaled']:
   peak,x=r[t+mode]
   rec[mode]=peak
   assert abs(sum(a*a for a in x)-1)<1e-10
   if ref:
    f,y=ref[t+'fixed']
    rec[mode+'_sim']=sum(a*b for a,b in zip(x,y,strict=True))
    rec[mode+'_error']=abs(peak-f)
    if s==1.25:assert abs(1-rec[mode+'_sim'])<1e-10
  rows.append(rec)
  print(*rec.values())
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,max(rows,key=len).keys())
  w.writeheader()
  w.writerows(rows)
for h,d,s in sorted(data):
 if s!=1.25:continue
 for t in ['peak','envelope']:
  for new in (False,True):
   g=[r for r in rows if r['h']==h and r['dt']==d and r['signal']==t and r['width']!=1.25 and (not new or r['width'] not in (1.625,1.75))]
   if g:print('wins',h,d,t,new,sum(r['scaled_sim']>r['fixed_sim'] for r in g),len(g),*[statistics.median(r[m+'_sim'] for r in g) for m in ['scaled','fixed']])
