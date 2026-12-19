from pathlib import Path
import json,math,csv
files=sorted(Path('../../round1362/angle/results/1362').glob('*/*.out'))
a={}
for f in files:
 x,=[r for r in json.loads(f.read_text()) if r['eps']==0]
 key=x['h'],x['dt'],x['angle']
 assert key not in a and len(x['trace'])==30001
 a[key]=x
def first(y):return next((i*.5 for i,v in enumerate(y) if abs(v)>=.001),None)
def peak(y):return max(map(abs,y))
print(len(a),'of 24 batches')
rows=[]
for h,d in sorted({k[:2] for k in a}):
 if any((h,d,j) not in a for j in range(8)):continue
 q=[a[h,d,j]['trace'] for j in range(8)]
 for j,u in enumerate(q):
  assert abs(peak(u)-a[h,d,j]['drift'])<1e-10 and first(u)==a[h,d,j]['cross']
 coeff=[((u+v+w+z)/4,(u-w)/2,(v-z)/2) for u,v,w,z in zip(*q[::2])]
 for end in [7500,15000]:
  n=2*end+1
  floor=max(abs(m)-math.hypot(c,s) for m,c,s in coeff[:n])
  common=next((i*.5 for i,v in enumerate(zip(*q)) if i<n and (min(v)>=.001 or max(v)<=-.001)),None)
  errs=[]
  for j in [1,3,5,7]:
   t=j*math.pi/4
   y=[m+c*math.cos(t)+s*math.sin(t) for m,c,s in coeff[:n]]
   u=q[j][:n]
   error=peak([v-w for v,w in zip(y,u)])
   errs.append(error)
   rows.append(dict(h=h,dt=d,stop=end,angle=j,error=error,actual=peak(u),predicted=peak(y),cross=first(u),predCross=first(y),floor=floor,common=common))
  print(h,d,end,'error',max(errs),'floor',floor,'minus error',floor-max(errs),'common',common,'crossings',[(r['cross'],r['predCross']) for r in rows[-4:]])
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
