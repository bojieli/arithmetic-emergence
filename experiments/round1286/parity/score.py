from pathlib import Path
from jobs import schedule
import csv,math,cmath
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
seen=set();rows=[];bad=0;check=0
def unwrap(a):
 q=[cmath.phase(a[0])]
 increments=[cmath.phase(v*u.conjugate()) for u,v in zip(a,a[1:])]
 for x in increments:q.append(q[-1]+x)
 return q,min(map(abs,a))>.05*abs(a[0]) and min(increments)>0 and max(increments)<math.pi
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name not in seen
 seen.add(f.name)
 s,h,d,ell,F,seed,mode=expected[f.name]
 z=[list(map(float,l.split())) for l in f.read_text().splitlines()]
 assert len(z)==2401*5
 for i,x in enumerate(z):
  assert len(x)==14 and (x[0],x[1])==((i//5)*.5,i%5) and all(map(math.isfinite,x))
 for det,offset in [('average',6),('slice',10)]:
  for clock,m in [('ordinary',offset),('central',offset+2)]:
   raw=[[complex(x[m],x[m+1]) for x in z[i::5]] for i in range(5)]
   u=[unwrap(a) for a in raw]
   bad+=sum(not valid for _,valid in u)
   odd=[];even=[]
   for i in (1,3):
    dif=[.5*cmath.phase(x*y.conjugate()) for x,y in zip(raw[i],raw[i+1])]
    check=max(check,max(abs(t-.5*(x-y)) for t,x,y in zip(dif,u[i][0],u[i+1][0])))
    odd.append(max(map(abs,dif)))
    even.append(max(abs(.5*(cmath.phase(x*b.conjugate())+cmath.phase(y*b.conjugate()))) for x,y,b in zip(raw[i],raw[i+1],raw[0])))
   for part,peaks,p in [('odd',odd,1 if det=='slice' else (5 if mode else 3)),('even',even,2)]:
    slope=math.log2(peaks[0]/peaks[1])
    rows.append(dict(h=h,dt=d,seed=seed,mode=mode,detector=det,clock=clock,part=part,strong=peaks[0],weak=peaks[1],power=slope,pred=p,status='unreadable' if not all(v for _,v in u) else 'unresolved' if min(peaks)<1e-10 else 'miss' if abs(slope-p)>.2 else 'pass'))
print(len(seen),'of',len(expected),'batches, unreadable',bad,'max odd unwrapping discrepancy',check)
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for det,part in [('average','odd'),('slice','odd'),('average','even'),('slice','even')]:
  for mode in (0,1,2):
   g=[x for x in rows if x['mode']==mode and x['detector']==det and x['part']==part]
   if not g:continue
   print(det,part,mode,len(g),'pass miss unresolved',*[sum(x['status']==k for x in g) for k in ('pass','miss','unresolved')],'range',min(x['power'] for x in g),max(x['power'] for x in g),'min weak',min(x['weak'] for x in g))
