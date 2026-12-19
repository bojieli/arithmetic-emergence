import math,cmath,csv
from pathlib import Path
from jobs import schedule
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
seen=set();rows=[];control=[];energy=[];passed=[]
def unwrap(a):
 increments=[cmath.phase(v*u.conjugate()) for u,v in zip(a,a[1:])]
 passed.append(min(map(abs,a))>.05*abs(a[0]) and min(increments)>0 and max(increments)<math.pi)
 q=[cmath.phase(a[0])]
 for x in increments:q.append(q[-1]+x)
 return q
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name not in seen
 seen.add(f.name)
 s,h,d,ell,F,seed=expected[f.name]
 z=[list(map(float,l.split())) for l in f.read_text().splitlines()]
 assert len(z)==2401*5
 for i,x in enumerate(z):
  assert len(x)==14 and (x[0],x[1])==((i//5)*.5,i%5) and all(map(math.isfinite,x))
  assert x[5]>=x[4]>0 and (0<x[3]<=x[2] if x[0] in (0,1200) else x[2]==x[3]==0)
 v=[z[i::5] for i in range(5)]
 ref=Path(f'../../round1279/dilate/1.25_{h}_{round(h/d)}_1.csv')
 if ref.exists():
  a=list(csv.DictReader(ref.open()))
  assert len(a)==2401
  for x,y in zip(v[0],a):
   control.append(max(abs(u-float(y[k])) for u,k in zip(x[4:10],['inner','core','ar','ai','br','bi'])))
 for i,a in enumerate(v):
  energy.append(dict(h=h,dt=d,seed=seed,eps=[0,.01,-.01,.005,-.005][i],retention=min(x[4] for x in a)/a[0][3],transfer=(a[0][5]-a[-1][5])/a[0][2],drift=abs(a[-1][2]/a[0][2]-1)))
 for det,offset in [('average',6),('slice',10)]:
  shifts=[];rates=[]
  for m in (offset,offset+2):
   phases=[unwrap([complex(x[m],x[m+1]) for x in a]) for a in v]
   rates.append((phases[0][-1]-phases[0][0])/1200)
   shifts.append([[x-y for x,y in zip(a,phases[0])] for a in phases[1:]])
  for k,clock in enumerate(('ordinary','central')):
   maxima=[]
   for i in (0,2):
    plus,minus=shifts[k][i:i+2]
    peak=max(map(abs,plus+minus))
    maxima.append(peak)
    age=max(abs(x/rates[0]-y/rates[1]) for j in (i,i+1) for x,y in zip(shifts[0][j],shifts[1][j]))
    rows.append(dict(h=h,dt=d,seed=seed,detector=det,clock=clock,eps=[.01,.005][i//2],peak=peak,odd=max(abs(x-y)/2 for x,y in zip(plus,minus)),even=max(abs(x+y)/2 for x,y in zip(plus,minus)),final_plus=plus[-1],final_minus=minus[-1],disagreement=age))
   for r in rows[-2:]:r['power']=math.log2(maxima[0]/maxima[1])
print(len(seen),'of',len(expected),'batches','control samples',len(control),'max absolute',max(control,default=None))
if rows:
 for name,data in [('summary',rows),('energy',energy)]:
  with open(name+'.csv','w') as f:
   w=csv.DictWriter(f,data[0]);w.writeheader();w.writerows(data)
 print('readable',sum(passed),'of',len(passed),'including repeated baselines')
 a=[x for x in energy if x['eps']]
 print('retained',sum(x['retention']>=.5 for x in a),'of',len(a),'minimum',min(x['retention'] for x in a),'transfer range',min(x['transfer'] for x in a),max(x['transfer'] for x in a),'max endpoint drift',max(x['drift'] for x in energy))
 for det,p in [('average',2),('slice',1)]:
  for clock in ('ordinary','central'):
   a=[x for x in rows if x['detector']==det and x['clock']==clock and x['eps']==.01]
   print(det,clock,'pass',sum(abs(x['power']-p)<=.15 for x in a),'of',len(a),'range',min(x['power'] for x in a),max(x['power'] for x in a),'max phase,age',max(x['peak'] for x in a),max(x['disagreement'] for x in a))
