import csv, math
from pathlib import Path
from jobs import schedule,multipliers
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
rows={};checks=[];copies=[];files=sorted(Path('results').glob('*/*.out'))
for f in files:
 n,T,d,h,g=expected[f.name]
 ref,=Path('../../round1345/horizon/results').glob(f'*/{n}_{T}_{d}_{h}.out')
 old=[float(z.split()[-1]) for z in ref.read_text().splitlines()]
 lines=f.read_text().splitlines()
 assert len(lines)==len(old)==600
 a=[]
 for k,line in enumerate(lines):
  *tags,v=map(float,line.split())
  assert tags==[n,100*(k//4+1),d,1,g,k%4] and math.isfinite(v) and v>0
  a.append(v)
 for i,m in enumerate(multipliers[g]):
  z=a[i::4];key=d,h,m
  if key in rows:
   assert m==1
   copies.extend(abs(x/y-1) for x,y in zip(z,rows[key]))
  rows[key]=z
  if m in (1,.99,1.01):
   slot={1:0,.99:2,1.01:3}[m]
   checks.extend(abs(max(z[:k+1])/v-1) for k,v in enumerate(old[slot::4]))
print(len(files),'of 8 batches',len(checks),'prefix checks',max(checks,default=None),len(copies),'repeat checks',max(copies,default=None))
assert max(checks+copies,default=0)<1e-8
def ratio(z):return max(z[48:])/max(z[:48])
with open('summary.csv','w') as f:
 w=csv.writer(f);w.writerow('dt h multiplier early endEarly late endLate ratio'.split())
 for (d,h,m),z in sorted(rows.items()):
  e=max(z[:48]);l=max(z[48:]);r=ratio(z)
  row=(d,h,m,e,100*(1+z.index(e)),l,100*(1+z.index(l,48)),r)
  w.writerow(row);print(*row)
  for key in [(2*d,h,m),(d,2*h,m)]:
   if key in rows:
    q=ratio(rows[key])
    if (q>1)!=(r>1) or abs(q/r-1)>.1:print('flag',key,q,r)
if len(files)==8:
 assert len(rows)==28 and len(checks)==2400 and len(copies)==600
 for h in (.5,1):
  print('fine dt',h,'interior', [m for m in (.995,.9975,1.0025,1.005) if ratio(rows[.00625,h,m])>1.05], 'outer',all(ratio(rows[.00625,h,m])<1 for m in (.99,1.01)))
