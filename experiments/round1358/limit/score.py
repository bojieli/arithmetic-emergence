import math,csv,collections,statistics
from pathlib import Path
seeds={}
for line in open('seeds.txt'):
 s,k,x,y=map(float,line.split());seeds[int(s),int(k)]=complex(x,y)
def response(path):
 z=collections.defaultdict(list)
 for line in open(path):
  n,d,i,j,k,*v=map(float,line.split())
  z[int(n),d].append((int(i),int(j),int(k),[complex(x,y) for x,y in zip(v[::2],v[1::2])]))
 return z
def peak(v):return max(map(abs,v))
def sub(a,b):return [x-y for x,y in zip(a,b,strict=True)]
table=response('coeff.txt')
assert len(table)==21
rad=sum(.25*r*r*math.exp(-r*r/4900) for r in range(1,1699))
a=.009208151015845567/512;b=1e-6/64
traces={};rows=[];groups=collections.defaultdict(list)
for (n,d),terms in sorted(table.items()):
 for s in range(9,20):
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
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
for k,g in sorted(groups.items()):
 print(k,'median right,trap,correction',*[statistics.median(x[j] for x in g) for j in ['right','trap','correction']],'trap above .1',sum(x['trap']>.1 for x in g))
cases=[]
for f in sorted(Path('../../round1346/dispersion/results').glob('*/*.out')):
 sig={}
 for l in f.read_text().splitlines():
  n,t,d,s,m,e,j,k,p,y,q,c=map(float,l.split())
  if j==9:sig[k,t]=y,y+c
 assert len(sig)==20
 r=dict(n=int(n),dt=d,seed=int(s))
 for ix,key in enumerate(['right','trap']):
  z=[.5*(sig[1,t][ix]-sig[-1,t][ix]) for t in range(100,1001,100)]
  r[key]=peak(sub(z,traces[n,d,s][ix]))/peak(z)
 cases.append(r)
if cases:
 with open('validation.csv','w') as f:
  w=csv.DictWriter(f,cases[0]);w.writeheader();w.writerows(cases)
print(len(cases),'of 24 batches, worst right and trap prediction error',*[max((r[k] for r in cases),default=None) for k in ['right','trap']])
