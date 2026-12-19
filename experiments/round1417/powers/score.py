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
ref=Path('../../round1359/refined/results')
old={(int(r['seed']),float(r['dt'])):r for r in csv.DictReader(open('../../round1416/amplitude/summary.csv'))}
rows=[];seen=set();checks=[];powers=[]
for f in sorted(Path('results').glob('*/*.out')):
 n,T,d,s=expected[f.name]
 assert f.name not in seen
 seen.add(f.name)
 train,=ref.glob('*/'+f.name)
 vals={};qs={};peaks={}
 for path,start in [(train,8),(f,10)]:
  lines=path.read_text().splitlines()
  assert len(lines)==40
  for i,line in enumerate(lines):
   *keys,p,v,q,c=map(float,line.split())
   t=100*(1+i//4);j=start+i%4//2;sign=(-1)**i
   assert keys==[n,t,d,s,2,6,j,sign] and q>0 and abs(v)<=p and math.isfinite(p+c)
   assert qs.setdefault(j,q)==q
   vals[j,t,sign]=v+c
   peaks[j,sign]=p
 for j in (10,11):
  for sign in (-1,1):powers.append(math.log2(peaks[j-1,sign]/peaks[j,sign]))
  assert abs(qs[j]/qs[9]/(2**(9-j))**2-1)<1e-8
 def series(j):
  return [(vals[j,t,1]-vals[j,t,-1])/2*qs[j]/qs[9]/2**(9*(9-j)) for t in range(100,1001,100)]
 h=traces[n,d,s][1]
 e2,e1=[sub(series(j),h) for j in (8,9)]
 def norm(z):return peak(z)/peak(h)
 for key,z in [('large',e2),('small',e1)]:checks.append(abs(norm(z)-float(old[s,d][key])))
 for j in (10,11):
  x=2**(9-j)
  e=sub(series(j),h)
  def loss(a,b):return norm([v-a*u-b*w for v,u,w in zip(e,e1,e2,strict=True)])
  rows.append(dict(seed=s,dt=d,j=j,base=norm(e),linear=loss(x,0),quadratic=loss(x*x,0),both=loss(2*x-x*x,(x*x-x)/2)))
assert max(checks,default=0)<1e-10
print(len(seen),'of 24 batches, power flags',sum(abs(p-7)>.1 for p in powers),'of',len(powers),'training error',max(checks,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for d,j in sorted(set((r['dt'],r['j']) for r in rows)):
  g=[r for r in rows if r['seed']!=1 and (r['dt'],r['j'])==(d,j)]
  if g:print(d,j,len(g),'median base linear quadratic both',*(statistics.median(r[k] for r in g) for k in ('base','linear','quadratic','both')))
