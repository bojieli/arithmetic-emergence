from jobs import schedule
from pathlib import Path
import math,csv
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
seen=set()
data={}
controls=[]
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name not in seen
 seen.add(f.name)
 n,T,d,seed,b=expected[f.name]
 z=[list(map(float,l.split())) for l in f.read_text().splitlines()]
 assert len(z)==6
 for i,(N,D,B,j,v,m,a) in enumerate(z):
  assert (N,D,B,j)==(n,d,b,i+8) and all(math.isfinite(x) and x>0 for x in z[i])
  data[n,d,b,j]=m,a
  if b==1 and j in (9,10):
   ref=next(Path('../../round1274/ladder/results').glob(f'*/{n}_100_{d}_1_6_1.out'),None)
   if ref:
    old=float(ref.read_text().splitlines()[int(14+j-9)].split()[-1])
    controls.append(abs(v/old-1))
print(len(seen),'of',len(expected),'batches',len(controls),'controls max relative',max(controls,default=None))
rows=[]
for n,d in sorted({(n,d) for n,d,*_ in data}):
 if (n,d,1,9) not in data:continue
 def ratio(b,j):
  m,a=data[n,d,b,j]
  return math.log2(a/m)
 base=ratio(1,9)
 for b in [.5,1,2]:
  if (n,d,b,9) not in data:continue
  for j in range(8,14):
   m,a=data[n,d,b,j]
   err=ratio(b,j)-(base-5*(j-9)-2*math.log2(b))
   rows.append(dict(n=n,dt=d,b=b,j=j,mean=m,alternating=a,ratio_bits=ratio(b,j),error_bits=err,heldout=b!=1 or j!=9))
  slopes=[math.log2(x/y) for x,y in zip(data[n,d,b,9],data[n,d,b,10])]
  print(n,d,b,'a',*[round(v,5) for v in slopes],'max error',round(max(abs(x['error_bits']) for x in rows[-6:]),5),'FAIL' if max(abs(slopes[0]-2),abs(slopes[1]-7))>=.1 else '')
 if all((n,d,b,9) in data for b in [.5,2]):
  slopes=[math.log2(x/y)/2 for x,y in zip(data[n,d,2,9],data[n,d,.5,9])]
  print(n,d,'b',*[round(v,5) for v in slopes],'equal j',round(9+base/5,5),'FAIL' if max(abs(slopes[0]-4),abs(slopes[1]-2))>=.1 else '')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 print('held out',sum(x['heldout'] for x in rows),'flags',sum(abs(x['error_bits'])>.25 for x in rows),'worst',max(abs(x['error_bits']) for x in rows))
