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
rows=[]
for f in sorted((root/'results').glob('*/*.out')):
 vals={};qs={8:set(),9:set()}
 for i,l in enumerate(f.read_text().splitlines()):
  n,t,d,s,k,e,j,sign,p,v,q,c=map(float,l.split())
  assert [n,t,k,e,j,sign]==[101,100*(1+i//4),2,6,8+i%4//2,(-1)**i]
  vals[int(t),j,sign]=v+c
  qs[j].add(q)
 assert len(vals)==40 and len(qs[8])==len(qs[9])==1
 ratio=qs[8].pop()/qs[9].pop()/512
 def get(j,sign):
  return [(vals[t,j,1]+sign*vals[t,j,-1])/2*(ratio if j==8 else 1) for t in range(100,1001,100)]
 a,b=get(8,-1),get(9,-1)
 target=traces[n,d,s][1]
 def err(x):return peak(sub(x,target))/peak(target)
 assert abs(peak(sub(b,target))/peak(b)-float(prev[s,d]['discrete']))<1e-10
 def ext(p):return err([(2**p*y-x)/(2**p-1) for x,y in zip(a,b)])
 rows.append(dict(seed=int(s),dt=d,large=err(a),small=err(b),power=math.log2(err(a)/err(b)),linear=ext(1),quadratic=ext(2),even=peak(sub(get(8,1),get(9,1)))/peak(get(9,1))))
assert len(rows)==24
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
for d in sorted({x['dt'] for x in rows}):
 g=[r for r in rows if r['seed']!=1 and r['dt']==d]
 for k in list(rows[0])[2:]:
  v=[r[k] for r in g]
  print(d,k,statistics.median(v),min(v),max(v))
