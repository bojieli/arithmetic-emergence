import math,csv,collections,statistics
from pathlib import Path
seeds={}
for line in open('../../round1358/limit/seeds.txt'):
 s,k,x,y=map(float,line.split());seeds[int(s),int(k)]=complex(x,y)
def response(path):
 z=collections.defaultdict(list)
 for line in open(path):
  n,d,i,j,k,*v=map(float,line.split())
  z[int(n),d].append((int(i),int(j),int(k),[complex(x,y) for x,y in zip(v[::2],v[1::2])]))
 return z
def peak(v):return max(map(abs,v))
def sub(a,b):return [x-y for x,y in zip(a,b,strict=True)]
table=response('../../round1358/limit/coeff.txt')
assert len(table)==21
rad=sum(.25*r*r*math.exp(-r*r/4900) for r in range(1,1699))
a=.009208151015845567/512;b=1e-6/64
traces={};rows=[];groups=collections.defaultdict(list)
for (n,d),terms in sorted(table.items()):
 if n!=101 or d not in [0,.00078125,.000390625]:continue
 for s in [1]+list(range(9,20)):
  K=n//2;den=math.sqrt(sum(abs(seeds[s,k])**2 for k in range(2,K)))
  u={k:seeds[s,k]/den for k in range(2,K)}
  mass=lambda k:math.sqrt((5-math.sqrt(5))/16)*math.sin(math.pi*k/n)/math.sin(math.pi/n)
  charge=rad*a*a*(mass(1)+sum(k*mass(k)*abs(u[k]*b)**2 for k in u))
  y=[0.]*20
  for i,j,k,z in terms:
   v=u[i]*u[j]*u[k]*(a*b)**3/charge
   for ix,c in enumerate(z):y[ix]+=(c*v).imag
  R=y[:10];H=[x+t for x,t in zip(R,y[10:],strict=True)]
  traces[n,d,s]=R,H
  if not d:continue
  lim=traces[n,0,s][0]
  x=dict(n=n,dt=d,seed=s,right=peak(sub(R,lim))/peak(lim),trap=peak(sub(H,lim))/peak(lim),correction=peak(sub(H,R))/peak(lim))
  rows.append(x);groups[n,d].append(x)
from jobs import schedule
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
assert len(expected)==24
seen=set();series={};powers=[];rows=[]
for f in sorted(Path('results').glob('*/*.out')):
 n,T,d,s=expected[f.name]
 assert f.name not in seen
 seen.add(f.name)
 lines=f.read_text().splitlines()
 assert len(lines)==40
 v={}
 for i,l in enumerate(lines):
  *keys,p,y,q,c=map(float,l.split())
  t=100*(1+i//4);j=8+i%4//2;k=(-1)**i
  assert keys==[n,t,d,s,2,6,j,k] and q>0 and abs(y)<=p and math.isfinite(p+c)
  v[j,k,t]=y,y+c,p
 for k in [1,-1]:powers.append(math.log2(v[8,k,T][2]/v[9,k,T][2]))
 for j in [8,9]:
  for kind,(u,w) in dict(positive=(1,0),negative=(0,1),even=(.5,.5),odd=(.5,-.5)).items():
   for ix in [0,1]:
    series[s,d,j,kind,ix]=[u*v[j,1,t][ix]+w*v[j,-1,t][ix] for t in range(100,1001,100)]
for (s,d,j,kind,ix),z in sorted(series.items()):
 co=series.get((s,d*2,j,kind,ix))
 row=dict(seed=s,dt=d,j=j,kind=kind,rule=['right','trap'][ix],change=peak(sub(z,co))/peak(z) if co else None,discrete=None,limit=None)
 if kind=='odd' and j==9:
  row['discrete']=peak(sub(z,traces[101,d,s][ix]))/peak(z)
  row['limit']=peak(sub(z,traces[101,0,s][ix]))/peak(z)
 rows.append(row)
print(len(seen),'of 24 batches, power flags',sum(abs(p-7)>.1 for p in powers),'of',len(powers))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k in sorted({(r['dt'],r['kind'],r['rule']) for r in rows}):
  g=[r for r in rows if r['seed']!=1 and r['j']==9 and (r['dt'],r['kind'],r['rule'])==k]
  for field in ['change','discrete','limit']:
   v=[r[field] for r in g if r[field] is not None]
   if v:print(k,field,len(v),statistics.median(v),max(v))
