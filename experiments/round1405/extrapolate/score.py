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
root=Path('../../round1359/refined')
prev={(int(x['seed']),float(x['dt'])):x for x in csv.DictReader((root/'summary.csv').open()) if x['kind']=='odd' and x['j']=='9' and x['rule']=='trap'}
pairs={};checks=[]
for f in sorted((root/'results').glob('*/*.out')):
 vals={}
 for i,l in enumerate(f.read_text().splitlines()):
  n,t,d,s,k,e,j,sign,p,v,q,c=map(float,l.split())
  assert [n,t,k,e,j,sign]==[101,100*(1+i//4),2,6,8+i%4//2,(-1)**i]
  if j==9:vals[int(t),sign]=v+c
 assert len(vals)==20
 key=int(s),d
 if key not in prev:continue
 assert key not in pairs
 odd,even=pairs[key]=tuple([(vals[t,1]+sign*vals[t,-1])/2 for t in range(100,1001,100)] for sign in (-1,1))
 for field,step in [('limit',0),('discrete',d)]:
  checks.append(abs(peak(sub(odd,traces[101,step,s][1]))/peak(odd)-float(prev[key][field])))
assert max(checks,default=0)<1e-10
def ext(f,c):return [(4*x-y)/3 for x,y in zip(f,c,strict=True)]
d=.000390625
rows=[]
for seed in [1]+list(range(9,20)):
 if not all((seed,t) in pairs for t in (d,d*2)):continue
 fine,fe=pairs[seed,d];coarse,ce=pairs[seed,2*d]
 lim,tf,tc=[traces[101,t,seed][1] for t in (0,d,2*d)]
 def err(x):return peak(sub(x,lim))/peak(lim)
 rows.append(dict(seed=seed,fine=err(fine),extrapolated=err(ext(fine,coarse)),adjusted=err(sub(fine,sub(tf,lim))),theory=err(ext(tf,tc)),evenCorrection=peak(sub(ext(fe,ce),fe))/peak(fe)))
print(len(rows),'of 12 pairs',len(checks),'checks',max(checks,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 fresh=[x for x in rows if x['seed']!=1]
 if fresh:
  for k in list(rows[0])[1:]:
   g=[x[k] for x in fresh];print(k,'median max',statistics.median(g),max(g))
  print('improved',sum(x['extrapolated']<x['fine'] for x in fresh),'of',len(fresh))
