from pathlib import Path
import csv,json,statistics
def key(x):return tuple(float(x[k]) for k in ['h','dt','seed'])
refs={key(r):r for r in csv.DictReader(open('../../round1431/archive/summary.csv')) if r['spacing']=='1' and r['eps']=='0.006'}
rows=[];checks=[]
for f in Path('results').glob('1343/*/*.out'):
 r,=json.loads(f.read_text());rows.append(r)
 for loc in ['site','observer']:
  for m in ['Gap','Rate']:
   k=loc+m
   checks.append(abs(float(refs[key(r)][k])-r[k]))
assert len(rows)==len(set(map(key,rows)))==24 and max(checks)<1e-7
print(len(rows),len(checks),max(checks))
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
for h,d in sorted({key(r)[:2] for r in rows}):
 for loc in ['site','observer']:
  for control in [False,True]:
   g=[r for r in rows if key(r)[:2]==(h,d) and (r['seed']==145)==control]
   print(h,d,loc,control,len(g),sum(x[loc+'Ripple']>x[loc+'Mean'] for x in g),*(round(statistics.median(x[loc+k] for x in g),7) for k in ['Mean','Ripple','Frequency','Low','High']))
