from pathlib import Path
from jobs import schedule
import array,math,cmath,csv,sys
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
seen=set();rows=[];refs={};checks=[]
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name not in seen
 seen.add(f.name)
 L,h,d,e,m=expected[f.name]
 a=array.array('d');a.frombytes(f.read_bytes())
 if sys.byteorder!='little':a.byteswap()
 assert len(a)==2401*8 and all(map(math.isfinite,a))
 z=[a[i:i+8] for i in range(0,len(a),8)]
 energy=z[::24]
 assert all(E>=Q>=I>=0 and I<=C for *_,E,Q,I,C in energy)
 row=dict(L=L,h=h,dt=d,e=e,mode=m,retention=min(x[6] for x in energy)/a[5],transfer=(a[7]-z[-1][7])/a[4],drift=max(abs(x[4]/a[4]-1) for x in energy))
 for j,name in [(0,'ordinary'),(2,'central')]:
  y=[complex(x[j],x[j+1]) for x in z]
  inc=[cmath.phase(v*u.conjugate()) for u,v in zip(y,y[1:])]
  low=min(map(abs,y))/abs(y[0])
  row[name]=low>.05 and min(inc)>0 and max(inc)<math.pi
  row[name+'_low']=low;row[name+'_min_step']=min(inc)
 row['pass']=row['ordinary'] and row['central'] and row['retention']>=.5 and row['drift']<.0001
 if not e:
  if h not in refs:refs[h]=list(csv.DictReader(open(f'ref{h}.csv')))
  assert len(refs[h])==len(z)
  diff=max(abs(val-float(y[key])) for i,(x,y) in enumerate(zip(z,refs[h])) for val,key in zip(x,['ar','ai','br','bi','total','non','inner','core'][:4 if i%24 else 8]))
  checks.append(diff)
 rows.append(row)
print(len(seen),'of',len(expected),'batches','spherical controls',len(checks),'worst absolute',max(checks,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for L,h in sorted({(r['L'],r['h']) for r in rows}):
  g=[r for r in rows if (r['L'],r['h'])==(L,h) and r['e']]
  if not g:continue
  print(L,h,len(g),'pass',sum(r['pass'] for r in g),'min retention',min(r['retention'] for r in g),'max drift',max(r['drift'] for r in g),'unreadable',sum(not (r['ordinary'] and r['central']) for r in g))
 data={(r['L'],r['h'],r['e'],r['mode']):r['retention'] for r in rows}
 for (l,h),(k,g) in [((4,1),(6,1)),((6,1),(8,1)),((8,1),(8,.5))]:
  delta=[abs(val-data[k,g,e,m]) for (L,H,e,m),val in data.items() if (L,H)==(l,h) and e and (k,g,e,m) in data]
  print(l,h,'to',k,g,len(delta),'max',max(delta,default=None),'flags',sum(x>.01 for x in delta))
