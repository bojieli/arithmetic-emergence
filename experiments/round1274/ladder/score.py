import math,csv,statistics
from pathlib import Path
from jobs import schedule
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
seen=set()
data={}
controls=[]
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name not in seen
 seen.add(f.name)
 n,T,d,s,e,en=expected[f.name]
 z=[list(map(float,l.split())) for l in f.read_text().splitlines()]
 assert len(z)==24
 ref=next(Path('../../round1268/band/results').glob('*/'+f.name),None)
 for i,(N,t,D,S,r,j,v) in enumerate(z):
  assert (N,t,D,S,r,j)==(n,T,d,s,i//4,[6,7,9,10][i%4]) and math.isfinite(v) and v>0
  data[n,d,s,r,j]=v
  if ref and r<2:
   old=float(ref.read_text().splitlines()[int((8-r)*8+3+i%4)].split()[-1])
   controls.append(abs(v/old-1))
print(len(seen),'of',len(expected),'batches',len(controls),'controls max relative',max(controls,default=None))
rows=[]
for n,d in sorted({(n,d) for n,d,*_ in data}):
 for r in range(6):
  k=n//2-r
  direct=min(abs(a)+abs(w*n-a*k)-2 for a in range(-13,14) for w in range(1,14))
  if direct!=2*r+1:print("shorter direct route",n,r,direct)
  L=n//2//k+1
  folded=2*L-2-int(n%k==0 or (n//2)%k==0)
  for j in [6,9]:
   slopes=[math.log2(data[n,d,s,r,j]/data[n,d,s,r,j+1]) for s in range(1,9) if (n,d,s,r,j) in data]
   if len(slopes)!=8:continue
   m=statistics.median(slopes)
   rows.append(dict(n=n,dt=d,gap=r,divisor=2**j,direct=direct,asymptotic=folded,median=m,low=min(slopes),high=max(slopes),passed=abs(m-(2*r+1))<.1))
 if len(rows)>=12 and rows[-1]['n']==n and rows[-1]['dt']==d:
  print(n,d,*[round(x['median'],4) for x in rows[-12:] if x['divisor']==512])
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in range(6):
  g=[x for x in rows if x['gap']==r and x['divisor']==512]
  print('gap',r,'passes',sum(x['passed'] for x in g),'of',len(g))
