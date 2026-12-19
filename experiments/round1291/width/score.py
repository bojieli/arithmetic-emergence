from jobs import schedule
from pathlib import Path
import array,math,cmath,csv,sys
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
seen=set();rows=[]
for path in sorted(Path('results').glob('*/*.out')):
 assert path.name not in seen
 seen.add(path.name)
 B,h,d,seed=expected[path.name]
 a=array.array('d');a.frombytes(path.read_bytes())
 if sys.byteorder!='little':a.byteswap()
 assert len(a)==2401*16 and all(map(math.isfinite,a))
 for m in range(2):
  v=[[complex(a[t+4*b+2*m],a[t+4*b+2*m+1]) for t in range(0,len(a),16)] for b in range(4)]
  row=dict(B=B,h=h,dt=d,seed=seed,clock=m)
  for label,z in zip(['base','fixed','scaled','mesh'],v):
   inc=[cmath.phase(y*x.conjugate()) for x,y in zip(z,z[1:])]
   low=min(map(abs,z))/abs(z[0])
   row[label+'_readable']=low>.05 and min(inc)>0 and max(inc)<math.pi
   row[label+'_min']=low
   row[label+'_min_step']=min(inc)
   row[label+'_diff']=max(abs(x-y) for x,y in zip(z,v[0]))/abs(v[0][0])
  rows.append(row)
print(len(seen),'of',len(expected),'batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for B,h,d in sorted({(r['B'],r['h'],r['dt']) for r in rows}):
  g=[r for r in rows if (r['B'],r['h'],r['dt'])==(B,h,d)]
  print(B,h,d,'seeds',len(g)//2,'unreadable seeds base,fixed,scaled,mesh',*[len({r['seed'] for r in g if not r[k+'_readable']}) for k in ['base','fixed','scaled','mesh']],'max error fixed,scaled,mesh',*[round(max(r[k+'_diff'] for r in g),12) for k in ['fixed','scaled','mesh']])
 print('scaled fine >2%',sum(r['h']==.5 and r['scaled_diff']>=.02 for r in rows),'mesh >=1e-7',sum(r['mesh_diff']>=1e-7 for r in rows))
