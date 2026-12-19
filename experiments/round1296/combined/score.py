from pathlib import Path
from jobs import schedule
import json,array,math,cmath,csv,sys
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
seen=set();rows=[];checks=[];local=[];outside=[]; signals=[]
def load(f):
 a=array.array('d');a.frombytes(f.read_bytes())
 if sys.byteorder!='little':a.byteswap()
 assert all(map(math.isfinite,a))
 return a
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name not in seen
 seen.add(f.name)
 L,h,d,e,m,seed=expected[f.name]
 a=load(f)
 assert len(a)==9601*12
 z=[a[i:i+12] for i in range(0,len(a),12)]
 if not e:
  ref=Path('controls')/f.parent.name/(str(seed)+'.bin')
  if ref.exists():
   b=load(ref)
   assert len(b)==2401*9
   checks.append(max(abs(z[i][6]/a[5]-b[9*i+2]/b[1]) for i in range(0,2401,24)))
   signals.append(max(abs(z[i][k]-b[9*i+5+k]) for i in range(2401) for k in range(4)))
 else:
  ref=next(Path('../../round1295/rotation/results').glob('*/'+'_'.join(map(str,(L,h,d,e,m)))+'.out'),None)
  if ref:
   b=load(ref)
   local.append(max(abs(z[t][i]-b[t*12+i]) for t in range(9601) for i in range(4)))
 for stop in [1200,4800]:
  g=z[:2*stop+1]
  energy=g[::24]
  assert all(x[4]>=x[5]>=x[6]>0 and x[7]>=x[6] for x in energy)
  row=dict(seed=seed,L=L,h=h,dt=d,e=e,mode=m,stop=stop,retention=min(x[6] for x in energy)/a[5],transfer=(a[7]-g[-1][7])/a[4],drift=max(abs(x[4]/a[4]-1) for x in energy))
  for j,name,rate in [(0,'ordinary',.4156269377774534),(2,'central',.3594356706798569)]:
   raw=[complex(x[j],x[j+1]) for x in g]
   pos=[(q-1j*complex(x[j+8],x[j+9])/rate)/2 for q,x in zip(raw,g)]
   for label,y in [(name,raw),(name+'_forward',pos)]:
    inc=[cmath.phase(v*u.conjugate()) for u,v in zip(y,y[1:])]
    low=min(map(abs,y))/abs(y[0])
    row[label]=low>.05 and min(inc)>0 and max(inc)<math.pi
    row[label+'_low']=low;row[label+'_min_step']=min(inc)
  rows.append(row)
print(len(seen),'of',len(expected),'batches','matched-cadence spherical retention checks',len(checks),'max discrepancy',max(checks,default=None))
print("max R1292 projection discrepancy",max(signals,default=None))
print("matched R1295 cases",len(local),"max raw projection change",max(local,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for L,h,t in sorted({(r['L'],r['h'],r['stop']) for r in rows}):
  g=[r for r in rows if (r['L'],r['h'],r['stop'])==(L,h,t) and r['e']]
  if not g:continue
  print(L,h,t,len(g),'readable raw,forward',*[sum(r['ordinary'+k] and r['central'+k] for r in g) for k in ('','_forward')],'min retention',min(r['retention'] for r in g),'max drift',max(r['drift'] for r in g))
 data={(r['L'],r['h'],r['e'],r['mode']):r['retention'] for r in rows if r['stop']==4800}
 for (l,h),(k,g) in [((4,1),(6,1)),((6,1),(8,1)),((8,1),(8,.5))]:
  delta=[abs(val-data[k,g,e,m]) for (L,H,e,m),val in data.items() if (L,H)==(l,h) and e and (k,g,e,m) in data]
  print(l,h,'to',k,g,len(delta),'max',max(delta,default=None),'flags',sum(x>.01 for x in delta))
